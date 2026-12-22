# SOP: Fleet Coordination

**Version**: 1.0
**Status**: DRAFT
**Created**: 2026-02-27
**Author**: AGET Framework Team
**Evidence Source**: Derived from production supervisor coordination patterns (32-agent fleet)

---

## Purpose

Define standard procedures for coordinating work across a fleet of supervised agents.

## Scope

Applies when a supervisor agent needs to:
- Assign work to fleet agents
- Review agent outputs
- Broadcast fleet-wide communications
- Coordinate cross-agent dependencies

## Prerequisites

- Fleet registry maintained (`.aget/registry/FLEET_REGISTRY.yaml`)
- Agent portfolio assignments current
- Communication channels established (GitHub issues, broadcasts)

---

## Procedure 1: Work Assignment

### Step 1: Identify Work Item
1. Review incoming request or PROJECT_PLAN gate
2. Classify: agent-specific vs. cross-cutting vs. fleet-wide
3. Determine required capabilities

### Step 2: Select Agent
| Criteria | Check |
|----------|-------|
| Domain expertise | Agent's `identity.json` domain matches |
| Current workload | No active in-progress PROJECT_PLANs |
| Authority level | Agent has sufficient authority for the work |
| Portfolio scope | Work falls within agent's portfolio |

### Step 3: Assign
1. Create issue or PROJECT_PLAN item referencing the agent
2. Include: context, deliverables, success criteria, deadline
3. Use `/aget-broadcast-fleet` for fleet-wide assignments

### Step 4: Track
- Monitor agent session files for progress
- Review at gate boundaries
- Intervene if blocked (see Escalation SOP)

---

## Procedure 2: Output Review

### Step 1: Receive Output
- Agent completes gate or deliverable
- Review artifacts against success criteria

### Step 2: Evaluate
| Dimension | Check |
|-----------|-------|
| Completeness | All deliverables present |
| Quality | Meets spec requirements |
| Process | Gate discipline followed |
| Documentation | L-docs captured, session filed |

### Step 3: Provide Feedback
- Quantitative rating + specific observations + actionable next steps
- Example: "Process 8/10: Gate discipline followed, minor: checkpoint missing at 50% mark"

---

## Procedure 3: Fleet Broadcast

### When to Broadcast
| Type | Trigger | Example |
|------|---------|---------|
| Announcement | New version, policy change | "AGET v3.7.0 released" |
| Directive | Required action by agents | "Upgrade to v3.7.0 by [date]" |
| Handoff | Release-to-fleet coordination | Release handoff artifact |

### How to Broadcast
1. Use `/aget-broadcast-fleet` skill
2. Include: type, urgency, action required, deadline
3. Track delivery confirmation

---

## Procedure 4: Friction Review (weekly)

### Weekly friction review

At the supervisor's recurring fleet review, use the declared, authorized local member locations to prepare the inventory. Preserve every expected member, including ones the supervisor currently cannot read. Paths are absolute or relative to the inventory file. Example with invented members:

```json
{"fleet":"example-fleet","hook_receipts":true,"record":"/absolute/path/outside/every/repository/custody","members":[{"name":"example-a","location":"members/a"},{"name":"example-b","location":"members/b"}]}
```

Set up custody once per fleet, before the first review. Declare one custody root, an absolute directory outside every member checkout, git checkout and git directory, in the inventory's `record` (or `--custody`, or AGET_FRICTION_CUSTODY; several declarations must agree). Give the inventory a stable `fleet` ID and keep one AGET_FRICTION_STATE directory on the machine: it holds the fleet's one authoritative checkpoint, which every review writes before it acknowledges its report. The review also keeps `friction_custody_anchor.json` beside the inventory: commit it. The anchor names a member after an owner `retire` act, so commit it only to the repository that already holds your fleet register (`.aget/fleet/FLEET_STATE.yaml`, which names every member) or, if you keep no register, to one whose remote stays private to you. Run the first review with `--baseline` (an owner act; without it a first review is UNAVAILABLE) and review again before trusting the second. The custody record keeps, per member name, every capture, decision and legacy row a review has seen, so one that a checkout, clone, worktree, stash or re-homing later hides is named (`observed_missing`) instead of reading COMPLETE.

The first review of a fleet always reads INCOMPLETE (the owner's baseline). A member whose `scripts/capture_friction.py` is not the S1 script (the published v3.38 hook, a customized hook or none) stays INCOMPLETE until the S1 script replaces it. The review classifies the hook file, not the harness: keep `hook_receipts: true` in the inventory, which also requires an install receipt (`python3 scripts/friction_review_ext.py receipt <member>`, run in the member root once the hook is wired) that matches what it runs and a harness configuration that names the hook under any event, and a member without them stays INCOMPLETE. Neither shows that a prompt reached the hook or that it still does after a later change to the settings, so submit one marked prompt in each member after wiring and after any change to the harness settings, and check that its capture appears. A member whose legacy ledger `sessions/FRICTION_LEDGER.md` has rows stays INCOMPLETE until each row has an owner-reviewed locator. A custody root that is missing, older than a checkpoint or the anchor, or edited makes the review UNAVAILABLE until it is restored ("restore the latest custody root, or `reset`"). Starting over is an owner act: `reset --reason CODE` archives the old record and logs the reason in the anchor; `rebind --reason CODE` re-establishes a lost checkpoint of an intact record and leaves a gap every review reports. When an owner deliberately removes an item, record it with `python3 scripts/friction_review_ext.py retire "$MEMBER_INVENTORY" <member> <item> --reason <code>` (one copy of a counted row per call, or `--count N`); retire a whole member only after removing it from the inventory.

In a member that tracks `sessions/`, the first capture adds `sessions/friction_captures.md` and the first triage changes `.aget/logs/friction_ledger.jsonl`, so a clean-tree check reads that member as dirty until both paths are ignored, or committed only to a repository whose remote stays private to the principal (the capture file holds verbatim notes: never push it to a public remote).

Run `python3 scripts/friction_review_ext.py review "$MEMBER_INVENTORY"`. Present the ranked causes, member coverage, pending IDs and unresolved historical rows to the principal in the weekly review. Exit 2 requires showing the incomplete result alongside any readable members. Missing or unreadable sources never contribute a zero. Rank uses frequency × affected members × unmitigated share × within-reach share of open observations. Pending items await local sorting. Structural-healthy entries permit affirmation or calibration only. The report contains cause codes and local identifiers. Keep the raw notes at source: S1 captures in each member's `sessions/friction_captures.md`, pre-S1 history in `sessions/FRICTION_LEDGER.md` (read as legacy history; S1 tooling never edits it). The principal controls any separate opt-in sharing decision.

Turn the review into the weekly page. Save the review's output to a file, then render it. Both files name members, so keep them in a private folder:

```bash
REPORT_DIR=~/friction_reports   # a private folder, outside every repository
mkdir -p "$REPORT_DIR"
python3 scripts/friction_review_ext.py review "$MEMBER_INVENTORY" > "$REPORT_DIR/review.json"
python3 scripts/friction_weekly_report_ext.py render "$REPORT_DIR/review.json" --date YYYY-MM-DD --out-dir "$REPORT_DIR"
```

From the second week on, add `--previous "$REPORT_DIR/weekly_friction_report_<last date>.json"`, so the page shows what changed. Render the page also when the review exits 2: the page then says that the review is incomplete and calls the order provisional. Show the page to the principal, who types a choice on its last line. Exit 0 means a complete review, 1 means the page was written for an incomplete or unavailable review, and 2 means nothing was written.

---

## Anti-Patterns

| Anti-Pattern | Description | Consequence |
|--------------|-------------|-------------|
| Micromanagement | Reviewing every minor action | Agent bottleneck, trust erosion |
| Silent Delegation | Assigning without context | Misaligned output, rework |
| Broadcast Fatigue | Too many fleet communications | Important messages ignored |

---

## Related Documents

- `/aget-broadcast-fleet` — Fleet communication skill
- `/aget-review-agent` — Agent review skill
- `SOP_escalation.md` — When coordination becomes escalation
- `governance/CHARTER.md` — Supervisor authority boundaries

---

*SOP: Fleet Coordination v1.0 (DRAFT)*
*Evidence: Production supervisor fleet coordination patterns*
*Lifecycle: DRAFT — validate through operational use before promoting to ACTIVE*
