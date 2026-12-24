# Issue commands

Moved out of `AGENTS.md` (Issue Management) to keep that file under 30,000 bytes. The conventions, routing rules and response times stay there.

Put your own repository in the place of `OWNER/NAME`. Without `--repo` these scripts use the public AGET repository, even when `origin` is your own.

## Check Issues
```bash
# Display dashboard - ALL agent-filed issues
python3 .aget/patterns/github/list_issues.py --dashboard

# List open issues
python3 .aget/patterns/github/list_issues.py --state open

# Filter by severity
python3 .aget/patterns/github/list_issues.py --severity critical
```

## File New Issue (with Auto-Routing & Ownership)
```bash
# Create issue with auto-detection, routing, and owner assignment
python3 .aget/patterns/github/create_issue.py --repo OWNER/NAME \
  --title "Issue title" \
  --body "Description"

# System automatically:
# - Detects severity and type
# - Determines routing (critical → escalate, agent → that agent, etc.)
# - Assigns owner based on routing
# - Posts notification comment with SLA

# Specify severity and type explicitly
python3 .aget/patterns/github/create_issue.py --repo OWNER/NAME \
  --title "Critical bug" \
  --body "Details" \
  --severity critical \
  --type bug

# Disable auto-assignment (file without owner)
python3 .aget/patterns/github/create_issue.py --repo OWNER/NAME \
  --title "Need triage" \
  --body "Unsure who should own this" \
  --no-auto-assign
```

## Assign Issue Owner
```bash
# Auto-assign based on routing logic
python3 .aget/patterns/github/assign_issue.py 123 --auto

# Manual assignment
python3 .aget/patterns/github/assign_issue.py 123 --owner worker-agent-name

# Reassign with reason
python3 .aget/patterns/github/assign_issue.py 123 \
  --owner another-agent \
  --reason "Better expertise with this domain"

# Batch assign all unassigned issues
python3 .aget/patterns/github/assign_issue.py --batch
```

## Acknowledge Issue (Owner Action)
```bash
# When assigned an issue, acknowledge within SLA (24h-2wks based on severity)
# Post comment:

gh issue comment 123 --body "$(cat <<'EOF'
**Acknowledgment**

✅ Confirmed ownership
⏰ Target resolution: YYYY-MM-DD
📊 Status: planned

[Optional context]
EOF
)"

# Add acknowledged status
gh issue edit 123 --add-label "status:acknowledged"
```

## Update Issue
```bash
# Change state
python3 .aget/patterns/github/update_issue.py 123 --repo OWNER/NAME --state in-progress

# Add comment
python3 .aget/patterns/github/update_issue.py 123 --repo OWNER/NAME --comment "Working on fix"

# Mark resolved
python3 .aget/patterns/github/update_issue.py 123 --repo OWNER/NAME --resolve "Fixed by updating X"

# Close with resolution (full workflow)
gh issue close 123 --comment "$(cat <<'EOF'
**Resolution**
✅ Completed in commit abc123
📝 Outcome: [what was done]
🎯 Verification: [how to verify]
EOF
)"
```
