# Profile V2 verification

Initial review: 2026-12-14. YEKDB release update: 2026-12-28.

Original profile commit: 4ef8114739a8436cc31bf644e1e8552f16c04192.
Remote backup: backup/profile-v1-2026-12-14. Development: feature/profile-v2.

## Evidence and limits

| Project | Reviewed evidence | Profile treatment |
| --- | --- | --- |
| YEKDB | README, pom.xml, ROADMAP, source listed below, [v2.0.0 release](https://github.com/EmreBEYS/YEKDB/releases/tag/v2.0.0) and [release workflow](https://github.com/EmreBEYS/YEKDB/actions/runs/52318344585) | Java 21; V1 complete; V2 released through Sprint 01-24. Includes opt-in MVCC, authenticated TCP server, Java client, JDBC and physical backup/restore. |
| YEKCompiler | README; crates/yek-lexer/src/lib.rs; crates/yek-parser/src/lib.rs | Rust, lexer and expression parser. No working C compilation or backend claim. |
| Telecom | README; tree contains docs/00–04 and simulations/00–04 | Five documented labs; results are repository records, not independently rerun Packet Tracer tests. |
| Earthquake | README, pyproject.toml, docs/final-report.md | V4 GIS research prototype, spatial validation, temporal analysis; failed minority damage-class recovery retained. Three-person team credited from project context. |
| Cleveland | README, src/preprocessing.py | Core research implemented; demo screenshot/tag pending in README. No clinical-use claim. |
| Data mining | README, docs/PROGRESS.md | 13 implemented sprints, 20 notebooks; adaptations and substitutes acknowledged. |
| Smart Dispatch | README, requirements.txt | Academic Flask/PostgreSQL prototype; not official municipal software. |
| Passenger Counter | README, passenger_counter/detector.py | YOLOv8s frame-level detection. No tracking, entry/exit or field deployment claim. |
| Data Structures | README | Core collections, trees and graphs; no graphical behavior inferred solely from repository name. |
| Transport DSS | README, src/simulation_core.py | Python desktop simulation prototype, not deployed fleet optimization. |
| Library | oskayfrt/Kutuphane-Odunc-Iade-Sistemi README and task table; developer project context | Four-person team. Personal integration, queue/stack, search/sort and storage scope. Public snapshot does not verify latest local release. |

All 27 owned repositories returned by the connection were considered. READMEs were reviewed where present;
empty onfitek-erp and scope-only security work were not promoted as implemented products.
The reference profile was inspected for numbered hierarchy and paired-card rhythm; its palette and artwork were not copied.

## YEKDB implementation verification

Paths below are relative to [YEKDB source](https://github.com/EmreBEYS/YEKDB/tree/main).
Source files were read, rather than relying solely on feature names in a README.

| Capability | Source |
| --- | --- |
| Java 21 | pom.xml source/target |
| SQL Parser | src/main/java/com/yekdb/query/parser/SqlParser.java |
| B+ Tree | src/main/java/com/yekdb/index/bplustree/BPlusTree.java |
| Storage / checkpoints | src/main/java/com/yekdb/storage/StorageEngine.java |
| Transactions / ACID-oriented mechanisms | src/main/java/com/yekdb/transaction/TransactionManager.java; WAL, recovery and locks below |
| Physical WAL | src/main/java/com/yekdb/storage/wal/WalManager.java |
| Crash recovery | src/main/java/com/yekdb/storage/recovery/CrashRecoveryManager.java |
| Buffer pool | src/main/java/com/yekdb/storage/buffer/BufferPoolManager.java |
| Query optimization | src/main/java/com/yekdb/query/optimizer/CostBasedJoinPlanner.java |
| Concurrency | src/main/java/com/yekdb/concurrency/InMemoryLockManager.java |
| MVCC | src/main/java/com/yekdb/transaction/MvccVisibilityManager.java; TransactionManager; src/test/java/com/yekdb/query/executor/MvccSqlIntegrationTest.java |

MVCC is opt-in per database, with statement/transaction snapshots and conservative VACUUM.
Visibility scans replace historical B+ tree access in this mode. The server owns the storage engine; clients connect over TCP rather than sharing the same data directory. ACID wording describes mechanisms, not formal certification.

### V2 release verification — 2026-12-28

- [Release notes](https://github.com/EmreBEYS/YEKDB/blob/v2.0.0/docs/Releases/YEKDB_2.0.0_Release_Notes.md) document V2 scope and its upgrade boundaries.
- [Release workflow](https://github.com/EmreBEYS/YEKDB/actions/runs/52318344585) succeeded; the published [assets](https://github.com/EmreBEYS/YEKDB/releases/expanded_assets/v2.0.0) include macOS arm64 DMG, Windows x64 EXE, embedded/server/client/JDBC JARs and checksum manifests.
- [Package smoke test](https://github.com/EmreBEYS/YEKDB/blob/v2.0.0/demo/PackageSmoke.java) exercises separate server, CLI and JDBC processes and reads back a marker after a disposable backup/restore.
- The [V2 benchmark report](https://github.com/EmreBEYS/YEKDB/blob/v2.0.0/docs/Benchmarks/V2.md) records higher small-workload SQL latency than V1. TLS and replication are not implemented; no production-readiness or speedup claim is made.

This profile update verifies published evidence, but does not independently rerun YEKDB or ML test suites or interactively install the packages.

## Technology and design

Rust is supported by YEKCompiler; Java by YEKDB; Python by ML/backend; JavaScript by web coursework;
C++ by CPP-OOP-PRACTICE. PostgreSQL/Flask/SQLAlchemy come from Smart Dispatch.
Windows/macOS/Linux reflect documented development/build environments, not equal expertise.
Unverified Spring/Kafka/Docker expertise is omitted.

Original banner URLs, name, typing animation, button destinations, view counter, slogan and closing quote
are preserved. Fifteen self-contained project/toolkit SVGs use system fonts and an opaque dark surface.
Project images prefer 390px and wrap on narrow screens; toolkit uses a mobile source.

Snake filenames and output branch remain compatible. Both output publishers share a concurrency group
and preserve the other's files. Third-party Actions are pinned to inspected commits.
Top-level permission is contents:read; only publishing jobs need contents:write.
Analytics use GitHub GraphQL; language share is bytes in public owned non-forks, not proficiency.
Failed generation publishes nothing, preserving last successful files. Refresh is daily at 00:00 UTC.

## Validation scope

scripts/validate_profile.py checks XML, forbidden SVG features, local paths, image alt text, balanced HTML,
nine sections, preserved identity and YAML structure/action pinning. Live HTTP and rendered layout
checks must be reported separately; valid markup alone does not prove either.
