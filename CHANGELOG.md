# Changelog

## [3.41.1] - 2026-12-29

### Fixed

- Wind down and the close skill ask for open steps as bullets under `## Pending Work`, which wake-up shows, and for the reason of each decision; wind down also counts the person's own steps and uncommitted work.
- Wake-up lists the open goals of `governance/GOALS.md` (`scripts/wake_up.py`).
- `AGENTS.md` names the heading for open steps.
- `sessions/README.md` calls the section "Pending Work".

### Changed

- Advanced the template's framework version from v3.41.0 to v3.41.1.

For framework changes, see the [core v3.41.1 release notes](https://github.com/aget-framework/aget/blob/v3.41.1/release-notes/v3.41.1.md).

## [3.41.0] - 2026-12-28

### Changed

- The close skill (`aget-close-session` 1.1.0): `--time-box`, `--retro` and `--observations` have one written meaning.
- Advanced the template's framework version from v3.40.2 to v3.41.0.

For framework changes, see the [core v3.41.0 release notes](https://github.com/aget-framework/aget/blob/v3.41.0/release-notes/v3.41.0.md).

## [3.40.2] - 2026-12-24

### Changed

- **Wind-down and sign-off commit only the files you staged with `git add`. Everything else stays on this computer only.** The script names them, at most 20 in each of its lists, and says how many more there are. Files that Git ignores are not named. Up to v3.40.1, both committed every file that Git did not ignore, and sign-off sent them; `.env` was ignored already, a name like `.env.local` was not. Run `git add <file>` for what belongs in the commit; to take a file back out before it, run `git restore --staged <file>`.
- **An agent made from v3.40.1 or earlier keeps its old session scripts until you replace them.** In its folder, `find -L . -name '*.py' -not -path '*/tests/*' -exec grep -lE 'add[^a-z]+-A' {} +` names each of them; keep a copy of yours, then copy the file with the same path from this release over it. In a supervisor that holds the migration kit it also names `scripts/migration_kit/after_run_check.py`, which only mentions the command in a comment: leave it as it is.
- `scripts/session_protocol.py wind-down` writes its session note to `sessions/`, which Git ignores here, and no longer to the top folder. `.aget/patterns/session/wind_down.py` still writes to `SESSION_NOTES/`, which Git does not ignore.
- `scripts/session_protocol.py note` says so when the note could not be saved.
- Sign-off names the files it sends. It sends nothing while an unsent commit holds a file that by its name is a password or key file (`.env` and its variants, `credentials.json`, `id_rsa`, `*.pem`), names the commits, and gives you a sentence for your coding agent that has the file taken out.
- `.aget/patterns/session/wind_down_safe.py` sends nothing from a branch that has no place on the remote yet, and prints the command that does.
- Sign-off says "Pushed" only when git reports that the push arrived.
- `.aget/patterns/github/migrate_issues.py` stops without `--repo OWNER/NAME`. Before, it sent the issues to the public AGET repository.
- The issue commands and the reasons for the size limit moved out of `AGENTS.md`, to `.aget/docs/ISSUE_COMMANDS.md` and `.aget/docs/CONFIGURATION_SIZE.md`.
- `README.md`: the Quick Start names the packages the checks need.
- Advanced the template's framework version from v3.40.1 to v3.40.2.

### Fixed

- `.aget/patterns/github/migrate_issues.py --dry-run` sent the issues for real. It now sends nothing.
- `setup.sh` runs once. A second run stops and changes nothing; before, it replaced `README.md` and that day's setup record. A `README.md` that is a link, or is not committed as it stands, is kept as `README.before-setup.md`. A committed one is replaced and stays in Git.
- `scripts/session_protocol.py`: a hand-over note stays until a wake-up has shown it. Before, the next command could remove it unread.
- `validate.sh` looks for the pattern folder where it is, `.aget/patterns/`, and for placeholders only in `AGENTS.md` and `README.md`.
- `scripts/permission_cleanup.py`: a second run on the same day no longer writes over the backup of your settings from the first.
- `.gitignore` leaves out more password and key files, and the backups of your Claude settings.

For framework changes, see the [core v3.40.2 release notes](https://github.com/aget-framework/aget/blob/v3.40.2/release-notes/v3.40.2.md).

## [3.40.1] - 2026-12-23

### Fixed

- `README.md` (Quick Start, step 2) and `CUSTOMIZATION_GUIDE.md`: the identity step now shows `"domain": "supervision"`, the value `tests/test_supervisor_role.py` requires. Before, the README said `your-domain` and the guide offered `coordination`, and the test failed.

### Changed

- Advanced the template's framework version from v3.40.0 to v3.40.1.

No breaking change. For framework changes, see the [core v3.40.1 release notes](https://github.com/aget-framework/aget/blob/v3.40.1/release-notes/v3.40.1.md).

## [3.40.0] - 2026-12-22

### Added

- `scripts/friction_weekly_report_ext.py`: turns one ranked friction review into a dated page with a line where the principal types a choice. If the review is not complete, the page says so and calls the order provisional. `sops/SOP_fleet_coordination.md` (Weekly friction review) says how to make it.

### Fixed

- `scripts/fleet_scope.py`: the MD5 file fingerprint is marked `usedforsecurity=False`, so Bandit rule B324 no longer reports it. The fingerprint value is unchanged.

### Changed

- Advanced the template's framework version from v3.39.1 to v3.40.0.

No breaking change. For framework changes, see the [core v3.40.0 release notes](https://github.com/aget-framework/aget/blob/v3.40.0/release-notes/v3.40.0.md).

## [3.39.1] - 2026-12-18

### Fixed
- `scripts/friction_review_ext.py` (sha256 `999e88af8313bc8b1c23dce3919a0e57679eb2d9f7806ddc2bbfdb1bd92a199b`): the git blob id is a SHA-1 identifier, not a security hash; that call is now marked `usedforsecurity=False`, so the B324 finding on it is gone from a member's security scan.
- `scripts/capture_friction.py` (sha256 `3629cf550032dbd9413416385996ee3383c65827f50d33326c1b4a0f9f4a47a5`) and `scripts/friction_review_ext.py`: in a git repository, a retried capture whose first attempt left no recovery mark now repairs the missing mark, or is refused, instead of reporting success with the mark missing, and the hook reads one stable client event ID: an `event_id` that is non-blank text or an integer is used (an integer is read as its text; before, a non-zero integer ID such as 12345 made the hook report UNAVAILABLE and drop the capture); blank text and any other type are ignored, and then a valid `message_id` is used if present, else the report is captured with no usable ID.
- `scripts/wind_down.py` (sha256 `27654d2df23faa216b76efddd58657558cd826187dc2310d442dea892da3c219`): a second wind-down in the same minute no longer overwrites the earlier session record; it creates the next free `_2`, `_3` file.

No new capability and no breaking change. For framework changes, see the [core v3.39.1 release notes](https://github.com/aget-framework/aget/blob/v3.39.1/release-notes/v3.39.1.md).

## [3.39.0] - 2026-12-07

### Added
- `scripts/capture_friction.py` (sha256 `a2449eb77c68d6d3b9458ab75153ca6a896dfda3dbc9adbe8304ca27ece0e6ab`) records a marked friction report verbatim in `sessions/friction_captures.md` under a durable capture ID, and `scripts/friction_review_ext.py` (sha256 `cfb007060596ce42934b5e3ab1662126063b0f7321b6dc0dda73754691629aa2`) sorts a capture by its ID and ranks a supervisor's members. The two files are copied together.
- `.claude/settings.json` wires the capture hook (one `UserPromptSubmit` command) and `.claude/skills/aget-record-friction/SKILL.md` ships the sorting skill; `.gitignore` now un-ignores `.claude/settings.json` so the wiring is versioned in a repository started from a template copy.
- Advanced the template's framework identity, manifest, governance headers and migration history from v3.38.0 to v3.39.0.

For framework changes, see the [core v3.39.0 release notes](https://github.com/aget-framework/aget/blob/v3.39.0/release-notes/v3.39.0.md).

## [3.38.0] - 2026-11-30

### Changed
- Updated `scripts/wind_down.py` (sha256 `e8342db21bed9c89ad1f3d76780b46b0b633e8d0cc59ed045790dcbf9b97050d`) to absorb the verified health-check denominator (`checks_total` excluding skipped checks, reported separately as `checks_skipped`), Markdown pending-work serialization, and UTC-offset session start-time handling while retaining the v3.37 health timeout and process-group cleanup.
- Advanced the template's framework identity, manifest, governance headers and migration history from v3.37.1 to v3.38.0.

For framework and migration-kit changes, see the [core v3.38.0 release notes](https://github.com/aget-framework/aget/blob/v3.38.0/release-notes/v3.38.0.md).

## [3.37.1] - 2026-11-04

### Changed
- Advanced the template's framework identity and migration history to v3.37.1. No template content changes: the fix in this patch (the migration kit's release-age default is now 0) is in the core framework's migration kit, which is not part of a template.
- Updated the template's version strings (configuration headers, governance documents, manifest and identity line) to 3.37.1.

## [3.37.0] - 2026-10-17

### Changed
- Wind-down health reports TIMEOUT separately from ERROR; set `AGET_WIND_DOWN_HEALTH_TIMEOUT` to an integer from 1 through 3600 seconds (default 120, with visible fallback for invalid values). TIMEOUT records an incomplete health observation and does not by itself fail session close.
- CI runs on `ubuntu-24.04` with `actions/checkout` v7 and `actions/setup-python` v7.
- Tests clear inherited Git repository-location variables, including `GIT_CONFIG`, before collection and stop Git repository discovery at the temporary directory root. Regression tests cover both behaviors.
- Advanced the template's framework identity, canonical-specification reference, README version mentions and migration history to v3.37.0.
- The project-context line in `AGENTS.md` now identifies this template as v3.37.0.
- Aligned governance document and 5D configuration version headers to v3.37.0.
- The knowledge README now identifies this template as part of AGET v3.37.0.

For framework changes, see the [core v3.37.0 release notes](https://github.com/aget-framework/aget/blob/v3.37.0/release-notes/v3.37.0.md).

Not in this release: The repaired close-authorization guard deferred from v3.36.0 is deferred again; see the core v3.37.0 release notes.

## [3.36.0] - 2026-10-10 - "Fleet migration kit for supervisors"

### Changed
- Round 2 reconciles the 3.36.0 updated/history dates to 2026-10-10 and replaces private producing-Aget authorship/provenance and internal fleet-upgrade references with public attribution and generic references. Runtime payload behaviour is unchanged.
- From v3.35.1, this template already carries the `scripts/study_topic.py` fix; it is unchanged in v3.36.0.
- The 2026-04-12 migration record under `.aget/evolution/` no longer carries the maintainer's local home path: the backup path it records now starts with `<framework-root>`.
- `manifest.yaml` `template.version` now reads 3.36.0. It had stayed at 3.4.0 since January 2026 while the other version fields moved.
- The project-context line in `AGENTS.md` now ends `v3.36.0`. It had stayed at `v3.13.0`.
- Advanced the template's framework identity and migration history to v3.36.0.
- No other template payload changes in this release. The fleet migration kit ships in the core repository (`scripts/migration_kit/`) and is not copied into this template.
- Not in this release: the repaired `scripts/close_authorization_guard.py`. This template still ships the guard at its 3.34.0 version; the repair is deferred to the next release. See `handoffs/CORRECTIONS_v3.35.0.md` rows 4 and 5 in `aget-framework/aget` for what to do until then.

## [3.35.1] - 2026-10-04 - "Weekly train"

### Fixed
- `scripts/study_topic.py`: when the relevance floor suppresses every hit, the zero-result branch reports the suppressed count and `--no-floor` instead of "novel topic".

### Changed
- Advanced the template's framework identity and migration history to v3.35.1.

## [3.35.0] - 2026-09-26 - "Receiver correctness"

### Fixed
- The strict close gate runs: `scripts/close_gate_lifecycle.py` and `specs/AGET_PROJECT_PLAN_SPEC.md` now ship with `scripts/close_gate_check.py`, and `/aget-close-project` passes the phase and disposition the gate requires. It does not yet catch every unfinished-row wording.

### Changed
- `/aget-propose-actions` v1.9.0 with `scripts/propose_actions_handoff_scan.py` and the updated `scripts/propose_actions_classify.py` (outcome gating; on-disk deferral scan; configurable handoff locations).

## [3.34.0] - 2026-09-13 - "Evidence that reaches its subject."

### Changed
- Synchronized canonical payload scripts with the v3.34.0 candidate.
- Repaired shipped-skill frontmatter so every SKILL.md carries a strictly-parseable description (C-34-01).

## [3.33.1] - 2026-08-30 - "Receiver-visible integrity"

### Changed
- Advanced the template's framework identity and migration history to v3.33.1.
- Preserved the v3.33.0 payload; this package carries release-coherence metadata only.

All notable changes to AGET will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).




## [3.33.0] - 2026-08-30

### Changed
- Payload converged with canonical; version surfaces aligned. This bump crosses two releases: v3.32.0 never reached the template tier.

## [3.31.1] - 2026-08-18 - "Receiver-Safe Close Gates"

### Changed
- Version coherence bump to framework v3.31.1. The receiver-safe close-gate correction remains a
  core package and is not propagated into this template by this patch.

---

## [3.31.0] - 2026-08-15 - "Ship What Was Already Built"

### Changed
- Version coherence bump to framework v3.31.0. See the canonical
  [aget CHANGELOG](https://github.com/aget-framework/aget/blob/v3.31.0/CHANGELOG.md)
  for the release contents: five verification instruments promoted to canonical,
  routable skill descriptions, and the accumulated fixes.

---

## [3.30.0] - 2026-08-09 - "Portable Skills, Continuous Cadence"

### Added
- Added a bounded, digest-addressed Agent Skills package with a shipped conformance validator and documented manual cross-client use.

### Changed
- Changed Agent Skills frontmatter to the current specification shape for the packaged subset.

### Documentation
- Documented that hooks, permissions, release gates, and structural enforcement do not travel with the package.

## [3.29.0] - 2026-08-01 - "Repair release truth and reduce principal decision work"

### Added
- Added Codex-native discovery for wake-up, study-topic, and save-state with explicit recovery.
- Added exact Claude Code and Codex CLI control-conformance evidence plus a one-view release decision contract.

### Changed
- Changed study-topic ranking so purpose weighting is effective and recency, searched surfaces, and external omissions are disclosed.

### Fixed
- Fixed distribution evidence so producer, distribution point, received state, and downstream behavior remain independent predicates.

## [3.28.0] - 2026-07-26 - "Make the gates fire"

**Release class**: governance-hardening — inward-facing. Expect changed *gate behaviour*, not new features.

### Changed
- Theme: enforcement that fires without being invoked. The release-gate battery gains a forced firing point at the irreversible act (tag / `push --tags` / `push --follow-tags`), and the Phase 7.1.5 release-quality score must carry a resolvable **independent** verification leg — a producer-run score no longer settles its own gate. Triage freshness becomes a measured SLO whose rollup detects *rollup-without-triage*, so measuring the queue cannot substitute for working it.

### Fixed
- Release metadata dates were never bumped: `version_bump.py` moved version strings but left `codemeta.json:dateModified` and `CITATION.cff:date-released` stale (3.27.0 shipped 07-18 carrying 07-11 dates).
- `study_topic.py` advertised the specification tier in its printed search contract while never searching it — every study reported zero specs (*manufactured absence*, not omission).
- Release-metric issue counts saturated at a page cap and recorded `0` on API failure, making a failed count indistinguishable from zero.
- The contract suite could not pass its own 60s pre-release timeout (528s, with 81% of runtime in three tests that re-ran the whole battery).

### Governance
- Test-requirement traceability: the 80% figure was a never-met pilot aspiration; replaced by a ratified floor at the measured **39%**, rising +5pp per minor release — a bar that blocks regression rather than blocking everything.
- Release-gate scope made explicit: **release-integrity** failures block a tag absolutely; **codebase-quality** debt is reported with a named owner and does not block.

## [3.27.0] - 2026-07-18 - "Finish & Verify"

### Changed
- Theme: the portfolio learns to FINISH (EC tick-state maintained signal CIS-010; CIS-008 Achieve-only re-spec; NASCENT typing backfill; L-doc ID injectivity remediation L1200-L1209 + tombstone registry) and the release learns to VERIFY what it shipped runs (migration Rung-4 behavioral verification + mandatory Behavioral Smoke; 3-axis tag-payload coherence [14 origins x tagged-tree paths x executed-surface]; single Corrections-since-tag surface; DoD ID-axis row-completeness ratchet; public-graph coherence joins computed DoD; verify-before-claim coverage matrix). Also: Transactional Execution doctrine + workspace convention in all template AGENTS.md; universal-skill conformance 14/14 (core + document-processor backfilled); single-slash permission-rule detector; dual-status mask scanner; wind-down double-fire guard; delegated-prompt date contract; Filing_Candidate L-doc marker standard.

## [3.26.0] - 2026-07-11

**Theme**: Signals & Contracts

- `wake_up.py` release-currency signal — session start reports when the local framework version is behind the latest release; silent when current (fail-soft).
- `health_check_ext.py` + `study_topic_ext.py` extension hooks — instance customization without forking Framework_Artifacts.
- `study_topic.py` search contract: surface manifest in output, keyword hygiene, token-boundary matching, ranking floor, `inbox/` surface joined.
- `/aget-close-project`: C-CLOSE-007 (closer mutates scaffold in place) + C-CLOSE-008 (has-it-run gate — executable deliverables need execution evidence pre-COMPLETE).
- Three-state check contract (PASS / FAIL / UNREACHABLE) + terminal-state vocabulary + verify-before-claim coverage matrix (canonical `docs/CONVENTION_*.md`).
- Fixes: `wake_up.py` session-glob case-fold; `check_skill_reliance_manifest.py` archetype-index paths; `close_gate_check.py` independence-WARN restore.

## [3.25.0] - 2026-07-04

**Theme**: Grounded Entities & Trusted Releases

- aget-ask production v1.0.0 (SKILL-045 + spec) — entropy-reducing clarification/followup with altitude filter.
- `study_topic.py`: active-plan detection fixed (case-insensitive, Plan_Status-first — live plans no longer render inactive) + knowledge/+ontology/ search areas.
- `capture_friction.py`: ledger entries carry a value-class (`owed` pending-triage default, CAP-FRIC-006).
- `wake_up.py`/`health_check.py`: reliance self-attestation (R-BND-001-03) + permission-accumulation gate.
- `close_gate_check.py`: closure-substance detection + release-close DoD guard wiring.
- Conformance model: reliance-only (D-1) — canonical-specs reference line added to AGENTS.md; no spec copies shipped.

## [3.22.0] - 2026-06-13

**Theme**: Skill-Support Delivery + Verify-at-Point-of-Use + Hygiene

- Framework version sync to 3.22.0. `/aget-propose-actions` skill updated to **v1.8.0** (Step 3.5 Self-Critique 10-point checklist + Type column; also clears accumulated v1.7.x propagation lag). New framework gates (`deploy_skill.py`, `check_claim_freshness.py`, `check_skill_coherence.py`, `validate_spec_binding.py`) are available in canonical `aget/scripts/` — copy as needed. No breaking changes.

## [3.21.0] - 2026-06-06

**Theme**: Always-On Fleet Operations (governance-scoped)

- Framework version sync to 3.21.0. No template content change (governance scaffolding for unattended operation lands in the canonical framework; see aget/CHANGELOG.md).

## [3.20.3] - 2026-05-31

- C-P3 health-check correctness fix (`check_structural_skill_frontmatter`) propagated to template consumer surface.

## [3.20.2] - 2026-05-31

- Consumer-surface delivery: C-F1/C-P1/C-P3 health & config checks delivered to templates.

## [3.20.0] - 2026-05-30

- Framework version sync to 3.20.0.

## [3.19.0] - 2026-05-23

- Framework version sync to 3.19.0.

## [3.18.0] - 2026-05-16

**Theme**: Aligned with framework v3.18.0 (Substrate Hygiene + Memory-Layer Self-Application; Hybrid A primary + B-tagged streams)

### Changed

- Version bump: 3.17.0 → 3.18.0 (framework alignment)
- `.aget/version.json` `aget_version` updated to 3.18.0

### Framework v3.18.0 Highlights

- `AGET_MEMORY_SURFACE_SPEC v0.2.0` canonical promotion (T1.16 + T2.37) — harness-vs-KB taxonomy formalized
- Verb Registry Currency (T1.9 = prior authoring project) — 37 Active + 4 Reserved verbs + 11 §Hierarchy Decisions pairs
- `/aget-create-initiative` Strict promotion (T2.46) — D71 verb-pair gap closed
- Homepage Fork C Hybrid (T1.12) — L941-L944 cluster closed structurally
- L908 family memory-layer closure (L960 + L963 + L964 graduated)

See [framework v3.18.0 release notes](https://github.com/aget-framework/aget/releases/tag/v3.18.0) for full details + DEFECT-2/4 acknowledgment.

---

## [3.17.0] - 2026-05-09

**Theme**: Aligned with framework v3.17.0 (Theme C3 — Canonical Coherence + Structural Self-Conformance)

### Changed

- Version bump: 3.16.0 → 3.17.0 (framework alignment)
- `AGENTS.md` `@aget-version` updated to 3.17.0
- Inherits framework v3.17.0 deliverables: framework-manager archetype formalization (Q4=A.2 disposition); T2.18 SOP_scope_lock_ceremony LANDED v1.0.0; T2.19 AGET_SKILL_LIFECYCLE_SPEC LANDED v1.0.0 with full V-test authoring; T2.20 AGET_FLEET_UPGRADE_SPEC v0.1 DRAFT; T2.23 AGET_TASK_ROUTING_SPEC v0.1 DRAFT.
- CAP-REL-030 + CAP-REL-031 (post-release CHANGELOG + tag validators) IMPLEMENTED (closes v3.16 sleeping CAPs); CAP-REL-032 + CAP-REL-033 grace-extended to v3.18.0 per Q1=B disposition.

### Compatibility

- **No breaking changes** in v3.17. Existing instances upgrade by version-bump only.
- Optional adoption: `framework-manager` archetype field in `.aget/identity.json`; existing `archetype` values continue to function.

---

## [3.16.0] - 2026-05-02

**Theme**: Aligned with framework v3.16.0 (Framework-Discipline Closure + Wave-1A Spec Contracts + /aget-go Production)

### Changed

- Version bump: 3.15.0 → 3.16.0 (framework alignment)
- `AGENTS.md` `@aget-version` updated to 3.16.0
- Release-triad skills retained (this template is in the release-execution archetype catalog per new CAP-TPL-016-07).

### Compatibility

- **No breaking changes** in v3.16. Existing instances upgrade by version-bump only.
- Optional adoption: `**Plan_Status**:` / `**Gate_Status:**` schema in new PROJECT_PLAN files (CAP-PP-003 disambiguation; backward-compatible).

---

## [3.15.0] - 2026-04-25

**Theme**: Aligned with framework v3.15.0 (Two-Level Model Coherence + Security Hardening)

### Changed

- Version bump: 3.14.0 → 3.15.0 (framework alignment)
- `AGENTS.md` `@aget-version` updated to 3.15.0

### Breaking

- **BC-001**: `.aget/version.json` old field names removed (e.g. `agent_name` → `aget_agent_name`). See `aget/docs/BREAKING_CHANGES_v3.15.md`.
- **BC-002**: `--fix` flag removed from `/aget-check-health` (SKILL-003). Use `/aget-enhance-health` instead.

---

## [3.14.0] - 2026-04-18

**Theme**: Aligned with framework v3.14.0 (v3.13 Loop Closure + Scope-Lock Discipline)

### Changed

- Version bump: 3.13.0 → 3.14.0 (framework alignment)
- `AGENTS.md` `@aget-version` updated to 3.14.0

### Notes

Per-template CHANGELOG entries for 3.12.0 and 3.13.0 were not individually maintained; template work in those cycles is captured in `aget-framework/aget/CHANGELOG.md`. Gap flagged for v3.14.x / v3.15 retrospective.

---

## [3.11.1] - 2026-04-04

### Changed

- Renamed `aget_housekeeping_protocol.py` → `health_check.py`
- Renamed `study_up.py` → `study_topic.py`
- Config key `skip_sanity` → `skip_health_check`

---
## [3.11.0] - 2026-03-28 - "Skill Conformance, Requirements & Hooks"

### Added

- **requirements/** directory scaffolded (L742 two-level model, #725)
- **.claude/hooks/** directory with README (ADR-008 Generator, #505)
- **governance_intensity** field in AGENTS.md (#732)

### Changed

- 17 skill SKILL.md files updated for L736 conformance (SICR, #678)
- "sanity check" → "health check" terminology (#658)
- RUBRIC.template.md v2.0 deployed

---

## [3.10.0] - 2026-03-21 - "Structural Enforcement"

### Added
- MUST-invoke directives for /aget-create-project and /aget-file-issue (D71)
- Gate Boundary Protocol: plan update + commit as structural proof of gate completion
- Skill Completion Signal pattern in /aget-create-project and /aget-enhance-spec
- SOP Phase -0.5: Content Sync governance (D69/GOV-040)
- SKILL_SPEC_TEMPLATE.yaml (#439)

### Changed
- Skill renames: aget-capture-observation → aget-record-observation, aget-capture-nugget → aget-record-nugget, aget-study-up → aget-study-topic (#480)
- `capture` verb retired from Learning family
- Gate Execution Discipline strengthened with MUST update + MUST commit

### Fixed
- Template hygiene: VERSION, classifier, SECURITY.md corrections (#574)

## [3.9.0] - 2026-03-15 - "Governance Enforcement"

### Added
- Gate 0: Spec Verification (MP-1) in project plan template
- Phase -1: Release Readiness governance in SOP

### Changed
- Version bump to v3.9.0 (5/5 artifact types)
- version_bump.py: extended to cover AGENTS.md, codemeta.json, CITATION.cff
- TEMPLATE_PROJECT_PLAN.md: mandatory Gate 0 added

### Fixed
- aget-enhance-spec: Phase 6 consistency (#418), phantom spec reference (#419)

 - 2026-03-08 - "Governance Maturation"

### Added
- AGENTS.md governance patterns: capability declarations, CLI feature adoption guidance
- `.claude/` scaffolding: settings.json, skills directory structure
- Skill: `aget-expand-ontology` v1.0.0 (optional, acquirable)
- Skill: `aget-enhance-spec` v1.1.0 (specification enhancement lifecycle)

### Changed
- Version bump to v3.8.0
- identity.json: `type` field added
- SOP headers: CAP-SOP-001 compliance
- Migration history entry added

### Notes
- See aget/CHANGELOG.md [3.8.0] for framework changes
- Part of Governance Maturation release (principle codification, deliverable conformance)

---

## [3.7.0] - 2026-03-05 - "Quality Reconciliation"

### Added
- AGENTS.md governance patterns backported (TEMPLATE_AGENTS_MD_SPEC v1.0.0)
- `.claude/` directory scaffolding for CLI feature adoption

### Changed
- Skill renames: `aget-studyup` → `aget-study-up`, `aget-healthcheck-*` → `aget-check-*`
- README positioning: evidence-based reframe, removed undemonstrated claims
- Version bump to v3.7.0
- Migration history entry added

### Notes
- See aget/CHANGELOG.md [3.7.0] for framework changes
- Part of Quality Reconciliation release (content integrity, SOP lifecycle, positioning reframe)

---

## [3.6.0] - 2026-02-21 - "Infrastructure Maturation"

### Added
- Universal skill: `aget-studyup` (focused KB research before implementation)
- Canonical script: `scripts/study_up.py`

### Changed
- Platform claims: "Claude Code, Codex CLI, Gemini CLI" (was "Claude Code, Cursor, Aider, Windsurf")
- Version bump to v3.6.0
- Migration history entry added

### Notes
- See aget/CHANGELOG.md [3.6.0] for framework changes
- Part of Infrastructure Maturation release (observability, content integrity, ontology)

---

## [3.5.0] - 2026-02-14 - "Archetype Customization"

### Added
- Archetype-specific skills: `aget-broadcast-fleet`, `aget-review-agent`, `aget-escalate-issue`
- Formal ontology: `ontology/ONTOLOGY_supervisor.yaml` (8 concepts, 3 clusters)
- Universal skill: `aget-file-issue` (14th universal)
- Evaluator-focused README narrative

### Changed
- SKILL_VOCABULARY.md v1.2.0 with SKOS reference
- README structure: "Why Supervisor?" value proposition

### Notes
- See aget/CHANGELOG.md [3.5.0] for framework changes
- Part of Archetype Customization release

---

## [3.4.0] - 2026-01-18 - "Session Skills Maturity"

### Added
- Session protocol enhancements (re-entrancy guard, calendar awareness)
- Template infrastructure: `sops/SOP_escalation.md`

### Changed
- Cross-CLI validation (Claude Code, Codex CLI, Gemini CLI)
- Governance formalization patterns

### Notes
- See aget/CHANGELOG.md [3.4.0] for framework changes

---

## [3.3.0] - 2026-01-11 - "Framework Alignment"

### Changed
- Updated to AGET framework v3.3.0
- Aligned with Shell Integration + Executable Knowledge Ontology release

### Notes
- See aget/CHANGELOG.md for framework changes
- L517 remediation: Template_Abandonment closure

---


## [3.2.1] - 2026-01-04 - "Version Inventory Coherence"

### Fixed
- **Version Consistency**: AGENTS.md, manifest.yaml, version.json now all show v3.2.1
- Part of L444 remediation (version inventory coherence)

### Notes
- Patch release to fix version inconsistencies from v3.2.0
- See aget-framework/aget CHANGELOG [3.2.1] for details

---

## [3.2.0] - 2026-01-04 - "Specification Architecture"

### Added
- Version sync with aget core v3.2.0

### Changed
- Version references updated across all files

### Notes
- Part of AGET v3.2.0 "Specification Architecture" coordinated release
- See aget-framework/aget CHANGELOG for full framework changes:
  - 7 new specifications
  - Naming conventions expanded (4 → 10 categories)
  - 6 new validators
  - INDEX.md + REQUIREMENTS_MATRIX.md

---

## [3.1.0] - 2026-01-04 - "Session Protocol Enhancements"

### Added
- **Complete Session Lifecycle Scripts**:
  - `wake_up.py`: Session initialization (R-WAKE-001 to R-WAKE-007)
  - `aget_housekeeping_protocol.py`: Mid-session sanity checks (R-SANITY-001 to R-SANITY-007)
  - `wind_down.py`: Session close with sanity gate (R-WIND-001 to R-WIND-006)
- **Cross-CLI Automation**: All scripts support `--json` output for Claude Code, Codex, Cursor

### Changed
- Version references updated across all files (manifest.yaml, identity.json, AGENTS.md)
- Scripts implement L038 (Agent-Agnostic) and L021 (Verify-Before-Modify)
- Pattern versions: session 1.2.0, housekeeping 1.1.0

### Notes
- Part of AGET v3.1.0 coordinated release
- See aget-framework/aget CHANGELOG for full framework changes

---

## [3.0.0] - 2025-12-28 - "5D Composition Architecture"

### Added
- **5D Directory Structure**: Organized agent composition
  - `.aget/persona/` - Identity and behavioral characteristics
  - `.aget/memory/` - Session handoffs and persistent state
  - `.aget/reasoning/` - Decision frameworks and policies
  - `.aget/skills/` - Patterns, SOPs, and automation scripts
  - `.aget/context/` - Environmental and domain information
- **v3.0 Contract Tests**: Updated test suite with SKIP_TEMPLATE_V2 pattern

### Changed
- `template` field replaces `roles` array
- `instance_type` field: `template` for templates, `aget`/`AGET` for instances
- `archetype` field: high-level classification
- Manifest version: 3.0

### Migration
- See `docs/FLEET_MIGRATION_GUIDE.md` in aget-framework/aget

---

## [2.10.0] - 2025-12-13 - "Capability Composition Architecture"

### Added
- **Capability Composition Architecture compatibility**
  - Framework now supports `capabilities[]` array in version.json
  - Agents can compose multiple capabilities onto base templates
  - See L330 (Capability Composition Architecture) for details

- **Theoretical Grounding Protocol** (L332)
  - Specifications should include `theoretical_basis:` sections
  - Maps AGET concepts to established theory (BDI, Actor Model, Cybernetics)

### Changed
- Version bump for v2.10.0 framework alignment

### Coming in v2.11.0
- CAPABILITY_SPEC_v1.0.yaml (formal capability schema)
- TEMPLATE_MANIFEST_SPEC_v1.0.yaml (composition declaration)
- capability-domain-knowledge implementation
- capability-structured-outputs implementation

### Notes
- **No structural changes required** for v2.10.0 compatibility
- Templates remain valid bases for capability composition
- v2.10.0 = Architecture defined | v2.11.0 = Architecture implemented

## [2.8.0] - 2025-11-08 - "Planning & Infrastructure"

### Added
- **Planning Framework v1.0**:
  - Decision tree for choosing planning approach
  - 5 templates: Enhancement, Gate, Project, Checkpoint, Critique
  - Integration with L274 (OKR), L275 (Multi-Gate), L42 (Gate Discipline)

- **Enhancement Filing Protocol**:
  - Systematic protocol for filing framework improvements
  - 5-section structure (Problem, Context, Solution, Benefits, Estimate)
  - Generalizability criterion (3+ agents benefit)

- **GitHub Tooling Improvements**:
  - Interactive issue filing (`make issue`)
  - Type taxonomy error handling
  - --learning flag for automatic learning document creation

### Changed
- Feature 10: Framework artifact consolidation to .aget/docs/releases/
- Naming conventions: Prefix meanings (private-/public-/my-) formalized

### Documentation
- Planning Guide v1.0 (comprehensive planning decision support)
- Enhancement Filing Protocol v1.0
- Naming Prefix Convention v1.0
- Planning Protocol Examples (14 examples)
- Fleet coordination patterns (supervisor-specific)

### Compatibility
- Fully backward compatible with v2.7
- New planning templates optional (existing approaches still work)

## [2.7.0] - 2025-10-13 - "Portfolio Governance"

### Added
- **Portfolio Governance System**:
  - `.aget/portfolios/` directory for fleet portfolio manifests
  - Portfolio-aware supervision across organizational boundaries
  - Classification enforcement (very_personal, confidential, private, public)
  - Cross-portfolio coordination protocols

- **Organizational Memory Patterns**:
  - Fleet-wide learning discovery framework
  - Standardized session metadata (v1.0) for coordination
  - Cross-agent knowledge sharing and pattern deployment

- **Learning Discovery Framework**:
  - Systematic learning capture from multi-agent operations
  - Learning reference validation for fleet deployments
  - Pattern deployment tracking and versioning

### Changed
- Enhanced wake protocol with fleet portfolio awareness
- Updated identity protocol to include portfolio coordinator status
- Improved multi-agent session coordination

### Documentation
- Portfolio manifests guide for supervisors
- Learning document standard (v1.0) for fleet coordination
- Session metadata standard for supervisor operations

### Compatibility
- Backward compatible with v2.6
- New portfolio field optional for non-fleet supervisors
- Existing supervisor agents work without portfolio assignment

## [2.6.0] - 2025-10-11 - "Configuration Management"

### Added
- **Configuration Size Management**:
  - 40,000 character limit for AGENTS.md (L146)
  - Size monitoring for complex supervisor configurations
  - Content extraction strategies for fleet coordination configs

- **Framework Positioning**:
  - Clarified supervisor role in AGET ecosystem
  - Updated positioning documentation
  - Landscape analysis for multi-agent coordination

- **Contract Test Validation**:
  - Enhanced contract test suite for supervisor agents
  - Fleet coordination validation
  - Multi-agent operation compliance testing

### Documentation
- Configuration size management for supervisors
- Framework positioning analysis
- Supervisor-specific best practices

### Compatibility
- Fully backward compatible with v2.5
- No breaking changes to supervisor contracts

## [2.5.0] - 2025-10-06 - "Validation"

### Added
- **Supervisor Template Creation**:
  - Initial supervisor template for fleet coordination
  - Multi-agent orchestration capabilities
  - Fleet management protocols

- **Contract Testing Framework**:
  - Core contract tests for supervisor identity
  - Automated validation of supervisor configuration
  - Fleet coordination validation

- **Identity Protocol**:
  - Standardized agent_name field (must match directory)
  - Instance type: "AGET" (supervisors are action-taking)
  - Domain field for coordination specialization
  - Recursive supervision model support (L99)

- **Validation Framework**:
  - Version compliance checking
  - Configuration consistency validation
  - Deployment verification standards (L93)
  - Fleet state verification

### Documentation
- Supervisor template creation guide
- Contract test documentation
- Identity protocol standards for supervisors
- Multi-agent coordination patterns

### Compatibility
- New template (no backward compatibility concerns)
- v2.5.0 established as supervisor version floor
- All new supervisor agents must pass contract tests

---

*Supervisor template tracks versions from v2.5.0 onwards (template creation release)*
*For earlier framework history, see worker template CHANGELOG*
