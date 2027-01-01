"""Reject an untagged manifest version too small for the commits it will ship."""

import re
import subprocess
import sys
import tomllib

# Exit status for a refused version, so that a caller can tell it from an error.
TOO_LOW = 3
STABLE_VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
SUBJECT = re.compile(r"^([A-Za-z][A-Za-z0-9-]*)(?:\([^)]+\))?(!)?:\s?.+$")
BREAKING_FOOTER = re.compile(r"^BREAKING[- ]CHANGE\b", re.MULTILINE)


def git(*args):
    return subprocess.check_output(("git", *args), text=True, encoding="utf-8")


def version_tuple(version):
    match = STABLE_VERSION.fullmatch(version)
    if match is None:
        raise ValueError(f"Expected a stable release version, got {version!r}")
    return tuple(map(int, match.groups()))


def minimum_version(released, messages):
    major, minor, patch = released
    required = released
    for message in messages:
        subject = SUBJECT.match(message.partition("\n")[0].strip())
        if (subject and subject[2]) or BREAKING_FOOTER.search(message):
            return major + 1, 0, 0
        if subject and subject[1] == "feat":
            required = max(required, (major, minor + 1, 0))
        if subject and subject[1] == "fix":
            required = max(required, (major, minor, patch + 1))
    return required


def main(candidate):
    manifest = tomllib.loads(git("show", f"{candidate}:Cargo.toml"))
    current = version_tuple(manifest["package"]["version"])
    tags = git("tag", "--list", "v*").splitlines()
    tag = max(
        (tag for tag in tags if STABLE_VERSION.fullmatch(tag[1:])),
        key=lambda tag: version_tuple(tag[1:]),
    )
    released = version_tuple(tag[1:])
    if current <= released:
        return

    # Match the pinned release action's commit classification, excluding merge
    # commits while including the commits they brought into the release.
    messages = git("log", "--no-merges", "-z", "--format=%B", f"{tag}..{candidate}").split("\0")
    required = minimum_version(released, messages)
    if current < required:
        version = ".".join(map(str, required))
        print(
            f"Refusing to tag {manifest['package']['version']}: commits since {tag} "
            f"require at least {version}. Merge a corrected version bump first.",
            file=sys.stderr,
        )
        raise SystemExit(TOO_LOW)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not re.fullmatch(r"[0-9a-f]{40}", sys.argv[1]):
        raise SystemExit("Expected the full SHA of the release candidate")
    main(sys.argv[1])
