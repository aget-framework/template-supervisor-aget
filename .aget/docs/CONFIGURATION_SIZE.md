# Configuration size

Moved out of `AGENTS.md` (Configuration Size Management, L146). The limit is 40,000 characters; `scripts/health_check.py` warns above 30,000 bytes.

## Why Size Matters

Large configuration files (>40k characters) cause performance degradation:
- Visible processing delays ("Synthesizing..." indicator)
- Increased latency on all commands (wake up, wind down, etc.)
- Degraded user experience

**Performance correlation** (per L146):
| Size | Wake Latency | User Experience |
|------|--------------|-----------------|
| <25k | <0.5s | Excellent (immediate) |
| 25-35k | <1s | Fast (minimal delay) |
| 35-40k | 1-2s | Borderline noticeable |
| >40k | 2-3s | Noticeable delay (⚠️) |

## For Template Users

**When customizing this template for your supervisor instance:**

1. **Monitor size as you add content:**
   ```bash
   # Check current size
   wc -c AGENTS.md
   ```

2. **Warning threshold: 30,000 bytes**
   - If approaching 30k, extract detailed content before adding more

3. **What to extract** (priority order for supervisor instances):
   - **Detailed protocols** → `.aget/docs/protocols/` (keep quick reference inline)
   - **Extended examples** → `.aget/docs/examples/` (verbose interaction examples)
   - **Helper tool documentation** → `.aget/docs/tools/` (tool usage with examples)
   - **Historical context** → `.aget/evolution/` (learnings and decisions)

4. **What to keep inline in your instance:**
   - Agent identity and role (your specific supervisor context)
   - Core protocols (wake/wind down/substantial change)
   - Commands you use frequently
   - Quick references (1-2 lines per concept)

## For Template Maintainers

**For template maintainers** (aget-framework contributors):

- **Target**: Keep template under 25k chars (provides 10k+ buffer for users)
- **Design principle**: Template is starting point, not comprehensive guide
- **Detailed guidance**: Move to `.aget/docs/` with inline references
- **Examples**: Link to external docs rather than embedding lengthy examples
