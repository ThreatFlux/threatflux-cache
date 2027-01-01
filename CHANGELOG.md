# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Raised the minimum `thiserror` requirement from 2.0.24 to 2.0.28 and the
  optional `serde_json` requirement from 1.0.157 to 1.0.158.

## [1.0.3] - 2026-12-29

### Changed

- Raised the minimum `tokio` requirement to 1.55.1 and `async-trait` to 0.1.95,
  and moved the development toolchain to Rust 1.101.0.

## [1.0.2] - 2026-12-26

### Changed

- Raised the minimum `tokio` requirement to 1.55.0, `serde` to 1.0.230 and
  `thiserror` to 2.0.24, and moved `rustix` to 1.1.7 in the lockfile.

## [1.0.1] - 2026-12-07

### Changed

- Raised the optional `serde_json` requirement to 1.0.157 and moved the
  development toolchain to Rust 1.100.1.

## [1.0.0] - 2026-11-22

### Changed

- Removed the unmaintained `chrono` dependency. Cache entries and search
  queries use `threatflux_cache::Timestamp`, and entry TTLs and ages use
  `threatflux_cache::SignedDuration`. See the
  [migration guide](docs/MIGRATING_TO_1.0.md).

## [0.2.4] - 2026-11-13

### Changed

- Updated the release tooling so publication runs one at a time, and moved the
  development toolchain to Rust 1.100.0.

## [0.2.3] - 2026-11-12

### Changed

- Refreshed the locked dependencies to their latest stable versions.

## [0.2.2] - 2026-10-31

### Changed

- Raised the minimum `tokio` requirement to 1.54.1, `thiserror` to 2.0.21 and
  the optional `serde_json` to 1.0.154, and moved the development toolchain to
  Rust 1.99.1.

## [0.2.1] - 2026-10-06

### Changed

- Refreshed every dependency requirement to the latest stable release,
  including `tokio` 1.53.1, `chrono` 0.4.45, `serde` 1.0.229, and
  `serde_json` 1.0.151. No API or snapshot-format change.
- Releases are cut by the ThreatFlux automation GitHub App and published to
  crates.io through trusted publishing, with no stored registry token. The
  release workflow now supports dry runs, tests every supported target, and
  attaches the crate package and a CycloneDX SBOM to the GitHub release.
- Every release asset now has a `.sha256` checksum file and a signed build
  provenance attestation, and the attached crate is checked to be identical
  to the package published on crates.io.

## [0.2.0] - 2026-08-03

### Added

- Explicit behavior, feature, persistence, migration, testing, security, and
  release documentation.

### Changed

- Prepared the 0.2.0 API and package metadata around the crate's supported cache
  and JSON snapshot functionality.
- Replaced per-key persistence files with a bounded, versioned JSON snapshot and
  atomic replacement on supported filesystems.
- Made startup and scheduled persistence errors visible, added explicit async
  `flush`, applied default TTLs, and consistently excluded expired reads.
- Added configuration validation and made capacity exhaustion explicit when
  eviction is disabled.
- Hardened CI, documentation, security, and release automation with pinned
  actions, least-privilege permissions, and reproducible package checks.
- Raised the minimum supported Rust version to 1.95.0.

### Removed

- Removed the nonfunctional `compression`, `openapi`, `metrics`, and `tracing`
  feature surfaces.
- Removed the standalone `json-serialization` feature; `filesystem-backend` now
  enables its JSON implementation directly.
- Removed Bincode snapshot support. Existing Bincode files are not readable by
  0.2.0; migrate or repopulate them before upgrading.
- Removed the 0.1 per-key JSON layout. Version 0.2 requires a clean directory or
  application-level export and repopulation.
- Removed `PersistenceConfig` paths and unreliable drop-time saving; backend
  construction selects the path and `Cache::flush` defines graceful shutdown.
- Removed the single-format `SerializationFormat` wrapper and unused
  `StorageStats`; custom backends now implement `size_bytes` explicitly.
- Removed the unused `EntryStatistics`, `CacheKeySer`, and `CacheValueSer`
  surfaces and the blanket `From<serde_json::Error> for CacheError` conversion.
- Removed unimplemented extended-search and relevance-scoring placeholders.
- Removed obsolete repository bootstrap scripts and agent-specific notes.

See [`docs/MIGRATING_TO_0.2.md`](docs/MIGRATING_TO_0.2.md) for upgrade guidance.

## [0.1.8] - 2025-08-14

### Changed

- Standardized CI, documentation, examples, dependency policy, and repository
  metadata.
- Declared the Rust version supported by the published package.
- Changed the package license to MIT.

### Fixed

- Corrected feature combinations and generic type usage in examples and tests.
- Improved filesystem filename sanitization and test coverage.

[Unreleased]: https://github.com/ThreatFlux/threatflux-cache/compare/v1.0.3...HEAD
[1.0.3]: https://github.com/ThreatFlux/threatflux-cache/compare/v1.0.2...v1.0.3
[1.0.2]: https://github.com/ThreatFlux/threatflux-cache/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/ThreatFlux/threatflux-cache/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/ThreatFlux/threatflux-cache/compare/v0.2.4...v1.0.0
[0.2.4]: https://github.com/ThreatFlux/threatflux-cache/compare/v0.2.3...v0.2.4
[0.2.3]: https://github.com/ThreatFlux/threatflux-cache/compare/v0.2.2...v0.2.3
[0.2.2]: https://github.com/ThreatFlux/threatflux-cache/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/ThreatFlux/threatflux-cache/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/ThreatFlux/threatflux-cache/compare/v0.1.8...v0.2.0
[0.1.8]: https://github.com/ThreatFlux/threatflux-cache/releases/tag/v0.1.8
