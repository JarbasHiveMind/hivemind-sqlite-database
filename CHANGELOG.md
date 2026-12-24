# Changelog

## [0.4.5a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.5a1) (2026-12-24)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.4a1...0.4.5a1)

**Closed issues:**

- Two processes that create the same new database file: one can stop with 'database is locked' [\#81](https://github.com/JarbasHiveMind/hivemind-sqlite-database/issues/81)

**Merged pull requests:**

- fix: wait when another process creates the database file [\#82](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/82) ([openvoiceos-bot](https://github.com/openvoiceos-bot))
- docs: README, docs index, navigation and agent hints [\#77](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/77) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.4.4a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.4a1) (2026-12-23)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a11...0.4.4a1)

**Merged pull requests:**

- fix: handle the errors of an encrypted database, and raise when a read fails [\#78](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/78) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.4.3a11](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a11) (2026-11-13)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a10...0.4.3a11)

**Merged pull requests:**

- Update dependency python to 3.15 [\#73](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/73) ([renovate[bot]](https://github.com/apps/renovate))

## [0.4.3a10](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a10) (2026-11-13)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a9...0.4.3a10)

**Closed issues:**

- Review SQL security [\#1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/issues/1)

**Merged pull requests:**

- chore\(tests\): drop tests/\_\_init\_\_.py so build\_tests cannot depend on import order [\#72](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/72) ([openvoiceos-bot](https://github.com/openvoiceos-bot))

## [0.4.3a9](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a9) (2026-09-07)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a8...0.4.3a9)

**Merged pull requests:**

- docs: fix DatabaseFactory.create\(\) call signature [\#68](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/68) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.3a8](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a8) (2026-09-07)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a7...0.4.3a8)

**Merged pull requests:**

- test: drop removed crypto\_key field from client round-trip tests [\#69](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/69) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.3a7](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a7) (2026-09-04)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a6...0.4.3a7)

**Merged pull requests:**

- refactor: drop the dead crypto\_key column/field [\#66](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/66) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.3a6](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a6) (2026-09-02)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a5...0.4.3a6)

**Merged pull requests:**

- test: fix e2e cache-invalidation helper to call invalidate\_user [\#64](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/64) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.3a5](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a5) (2026-08-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a4...0.4.3a5)

**Merged pull requests:**

- docs: expand AGENTS.md with org-wide agent conventions [\#62](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/62) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.3a4](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a4) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a3...0.4.3a4)

## [0.4.3a3](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a3) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a2...0.4.3a3)

## [0.4.3a2](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a2) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.3a1...0.4.3a2)

**Merged pull requests:**

- chore\(ci\): drop the broken, redundant Dependabot config [\#58](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/58) ([JarbasAl](https://github.com/JarbasAl))
- Update actions/setup-python action to v7 [\#49](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/49) ([renovate[bot]](https://github.com/apps/renovate))
- Update dependency python to 3.14 [\#8](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/8) ([renovate[bot]](https://github.com/apps/renovate))

## [0.4.3a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.3a1) (2026-08-10)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.2a1...0.4.3a1)

**Merged pull requests:**

- fix: worker thread can silently write to the real client db when a test only overrides .conn on the main thread [\#56](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/56) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.2a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.2a1) (2026-08-03)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.1a1...0.4.2a1)

**Merged pull requests:**

- fix: give each thread its own SQLite connection [\#54](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/54) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.1a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.1a1) (2026-08-03)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.0a7...0.4.1a1)

**Merged pull requests:**

- fix: index api\_key, queried on every client connect [\#52](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/52) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.0a7](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.0a7) (2026-07-31)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.0a6...0.4.0a7)

**Merged pull requests:**

- docs: rewrite README in Simplified Technical English [\#50](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/50) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.0a6](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.0a6) (2026-07-16)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.0a5...0.4.0a6)

**Merged pull requests:**

- Revert unauthorized automated merges \(\#44, \#45\) [\#47](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/47) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.0a5](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.0a5) (2026-07-16)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.0a4...0.4.0a5)

**Merged pull requests:**

- ci: release safely after fork merges [\#45](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/45) ([goldyfruit](https://github.com/goldyfruit))
- fix: advance last\_seen atomically [\#44](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/44) ([goldyfruit](https://github.com/goldyfruit))

## [0.4.0a4](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.0a4) (2026-07-04)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.0a3...0.4.0a4)

**Merged pull requests:**

- Update actions/checkout action to v7 [\#40](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/40) ([renovate[bot]](https://github.com/apps/renovate))

## [0.4.0a3](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.0a3) (2026-07-04)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.0a2...0.4.0a3)

**Merged pull requests:**

- test: hivescope e2e + CI [\#41](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/41) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.0a2](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.0a2) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.4.0a1...0.4.0a2)

**Merged pull requests:**

- docs: zero-to-hero README and /docs coverage [\#38](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/38) ([JarbasAl](https://github.com/JarbasAl))

## [0.4.0a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.4.0a1) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.3.0a4...0.4.0a1)

**Merged pull requests:**

- feat\(db\): schema v2 migration — fold legacy blacklist columns into metadata [\#32](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/32) ([JarbasAl](https://github.com/JarbasAl))

## [0.3.0a4](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.3.0a4) (2026-06-05)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.3.0a3...0.3.0a4)

**Merged pull requests:**

- ci: dedupe tests.yml — drop test-plain, rename to cipher-tests.yml [\#34](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/34) ([JarbasAl](https://github.com/JarbasAl))

## [0.3.0a3](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.3.0a3) (2026-05-20)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.3.0a2...0.3.0a3)

**Merged pull requests:**

- ci: pass PYPI\_TOKEN explicitly, drop secrets:inherit elsewhere [\#33](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/33) ([JarbasAl](https://github.com/JarbasAl))

## [0.3.0a2](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.3.0a2) (2026-05-18)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.3.0a1...0.3.0a2)

**Closed issues:**

- security: encrypted db [\#2](https://github.com/JarbasHiveMind/hivemind-sqlite-database/issues/2)

**Merged pull requests:**

- Preserve client metadata \(supersedes \#29\) [\#30](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/30) ([JarbasAl](https://github.com/JarbasAl))

## [0.3.0a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.3.0a1) (2026-04-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.2.1...0.3.0a1)

**Merged pull requests:**

- feat: add SQLCipher encryption support \(password kwarg\) [\#24](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/24) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.2.1) (2026-04-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.2.1a4...0.2.1)

## [0.2.1a4](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.2.1a4) (2026-04-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.2.1a3...0.2.1a4)

**Merged pull requests:**

- ci: sync publish workflows from shared templates [\#22](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/22) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.1a3](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.2.1a3) (2026-04-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.2.1a2...0.2.1a3)

**Merged pull requests:**

- Release 0.2.1a3 [\#21](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/21) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.2.1a2](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.2.1a2) (2026-04-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.2.1a1...0.2.1a2)

**Merged pull requests:**

- Release 0.2.1a2 [\#20](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/20) ([github-actions[bot]](https://github.com/apps/github-actions))
- Update actions/setup-python action to v6 [\#15](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/15) ([renovate[bot]](https://github.com/apps/renovate))
- Update actions/checkout action to v6 [\#9](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/9) ([renovate[bot]](https://github.com/apps/renovate))

## [0.2.1a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.2.1a1) (2026-04-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.2.0a1...0.2.1a1)

**Merged pull requests:**

- Release 0.2.1a1 [\#19](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/19) ([github-actions[bot]](https://github.com/apps/github-actions))
- fix: move pytest\_plugins to top-level conftest for pytest 9 compatibility [\#18](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/18) ([JarbasAl](https://github.com/JarbasAl))

## [0.2.0a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.2.0a1) (2026-04-15)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.0.4a2...0.2.0a1)

**Merged pull requests:**

- Release 0.2.0a1 [\#16](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/16) ([github-actions[bot]](https://github.com/apps/github-actions))
- feat: release 0.1.0 — tests, thread-safety, SQL injection fix [\#14](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/14) ([JarbasAl](https://github.com/JarbasAl))

## [0.0.4a2](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.0.4a2) (2025-12-19)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.0.4a1...0.0.4a2)

**Merged pull requests:**

- Release 0.0.4a2 [\#13](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/13) ([github-actions[bot]](https://github.com/apps/github-actions))
- chore\(deps\): update actions/setup-python action to v6 [\#12](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/12) ([renovate[bot]](https://github.com/apps/renovate))

## [0.0.4a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.0.4a1) (2025-12-18)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.0.3...0.0.4a1)

**Merged pull requests:**

- Release 0.0.4a1 [\#11](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/11) ([github-actions[bot]](https://github.com/apps/github-actions))
- chore: Configure Renovate [\#7](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/7) ([renovate[bot]](https://github.com/apps/renovate))

## [0.0.3](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.0.3) (2024-12-29)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.0.3a1...0.0.3)

**Merged pull requests:**

- Release 0.0.3a1 [\#6](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/6) ([github-actions[bot]](https://github.com/apps/github-actions))

## [0.0.3a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.0.3a1) (2024-12-29)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.0.2a1...0.0.3a1)

**Merged pull requests:**

- fix: move to dataclass + requirements.txt [\#5](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/5) ([JarbasAl](https://github.com/JarbasAl))

## [0.0.2a1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.0.2a1) (2024-12-29)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/0.0.1...0.0.2a1)

**Merged pull requests:**

- Release 0.0.2a1 [\#4](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/4) ([github-actions[bot]](https://github.com/apps/github-actions))
- fix: missing hivemind entrypoint in setup.py [\#3](https://github.com/JarbasHiveMind/hivemind-sqlite-database/pull/3) ([JarbasAl](https://github.com/JarbasAl))

## [0.0.1](https://github.com/JarbasHiveMind/hivemind-sqlite-database/tree/0.0.1) (2024-12-28)

[Full Changelog](https://github.com/JarbasHiveMind/hivemind-sqlite-database/compare/daef65cc35cbbd0492dc346a44c4faae577f4074...0.0.1)



\* *This Changelog was automatically generated by [github_changelog_generator](https://github.com/github-changelog-generator/github-changelog-generator)*
