import contextlib
import io
import subprocess
import tempfile
import unittest
from pathlib import Path

from check_release_version import TOO_LOW, main, minimum_version


class ReleaseVersionTest(unittest.TestCase):
    def test_breaking_commit_after_patch_bump_requires_major(self):
        self.assertEqual(
            minimum_version(
                (0, 2, 4),
                ["fix: improve cache writes", "chore: release v0.2.5", "fix(deps)!: change types"],
            ),
            (1, 0, 0),
        )

    def test_breaking_footer_takes_precedence_over_subject(self):
        self.assertEqual(
            minimum_version(
                (1, 4, 1),
                ["chore: update types\n\nBREAKING CHANGE: revise the public entry type"],
            ),
            (2, 0, 0),
        )

    def test_feature_after_patch_bump_requires_minor(self):
        self.assertEqual(
            minimum_version((1, 4, 1), ["chore: release v1.4.2", "feat: add lookup"]),
            (1, 5, 0),
        )

    def test_additional_fix_fits_existing_patch(self):
        self.assertEqual(
            minimum_version((1, 4, 1), ["chore: release v1.4.2", "fix: restore lookup"]),
            (1, 4, 2),
        )

    def test_candidate_is_checked_without_the_commits_after_it(self):
        def git(*args):
            settings = ("user.name=t", "user.email=t@example.com", "commit.gpgsign=false", "tag.gpgsign=false")
            options = [part for setting in settings for part in ("-c", setting)]
            return subprocess.check_output(("git", *options, *args), text=True).strip()

        def commit(version, message):
            Path("Cargo.toml").write_text(f'[package]\nversion = "{version}"\n', encoding="utf-8")
            git("add", "Cargo.toml")
            git("commit", "--quiet", "--allow-empty", "--message", message)
            return git("rev-parse", "HEAD")

        with tempfile.TemporaryDirectory() as directory, contextlib.chdir(directory):
            git("init", "--quiet")
            commit("1.0.0", "feat: first release")
            git("tag", "v1.0.0")
            release = commit("1.0.1", "fix: restore lookup")
            later = commit("1.0.1", "feat: add lookup")
            main(release)
            with contextlib.redirect_stderr(io.StringIO()) as errors:
                with self.assertRaises(SystemExit) as refusal:
                    main(later)
            self.assertEqual(refusal.exception.code, TOO_LOW)
            self.assertIn("require at least 1.1.0", errors.getvalue())
