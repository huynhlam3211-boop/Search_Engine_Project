# Working-tree review and Understand Anything refresh

The dashboard warning reports 162 paths: 160 Archify artifacts, one dependency lockfile, and one documentation file. No application source or test changes were found.

| Category | Warning paths | Classification |
|---|---:|---|
| `.archify/` | 160 | Generated diagrams, screenshots, specifications, verification reports and export helper scripts |
| `desktop-app/package-lock.json` | 1 | Dependency lock metadata; the diff removes 22 libc arrays (66 lines), with no package/version changes |
| `docs/HUONG_DAN_PIPELINE_TIM_KIEM.md` | 1 | New source-reading documentation; preserved in the graph |
| Application logic and tests | 0 | No working-tree code/test changes |
| `.ua/` | 0 in dashboard | Analysis artifacts; 173 paths in the initial raw Git audit, already excluded by the dashboard |

Floorplan contains 64 generated files and already ignores itself in Git. The targeted runtime/build inventory also found 262 generated build files and 6 crawl/index files; these are already Git-ignored. The seed corpus is intentional input, not disposable output. Documentation authoring files and scripts remain eligible for analysis.

## Exclusion update

Updated `.ua/.understandignore` to exclude `.archify/`, `floorplan/`, analysis outputs, Maven/Node/compiler output, crawl corpora/index backups, JVM crash logs, and LaTeX compiler intermediates. Explicit exceptions preserve the seed corpus, backend tests/fixtures, and frontend tests. `.gitignore`, the Git index, and application files were not changed.

## Graph refresh

The bundled scanner reduced the graph inventory from 328 to 280 files. All retained files matched their existing content fingerprints, so the reviewed declarations were retained and excluded-artifact nodes removed. Internal imports were re-extracted with the bundled resolver; fingerprints were regenerated with the bundled helper. 2265 source/test nodes and 63 test files are unchanged. All 36 detailed lessons and 12 focused tour steps remain. Backups are under `.ua/refresh-backup-2026-11-29T07-28-51-642Z`.

The normal HEAD-only incremental updater refused the uncommitted Markdown guide. No commit/stash/revert was performed. This refresh reconciled the verified unchanged working-tree inventory instead, and records that mode in metadata.

## Warning verification

Warning resolved: **no**. The actual freshness API returns `dirty` with 162 paths after refresh. This version uses Git status directly and does not consult .understandignore. Excluding artifacts from the knowledge graph cannot make untracked files disappear from Git. Suppressing the remaining warning would require a separate Git-ignore/commit/stash decision; none was made.

No files were deleted. Hash verification confirms every pre-existing non-.ua file in the Git inventory is unchanged. Full per-file classifications and ignored runtime/build inventory are in `working-tree-audit-before.json`; graph validation is in `filtered-refresh-validation.json`.
