# PM Synthesis

## Procedure

1. **Collect.** Gather all persona blocks. n = the number of personas that returned. List any selected persona that didn't.
2. **Cluster.** Group frictions that describe the same underlying problem in different words into themes. For each theme record: the distinct persona IDs, which segments they belong to, the highest severity, and the 2 most telling quotes.
3. **Rank.** Themes with any blocker come first. After that, sort by distinct persona count, then by severity. A complaint from one persona drops to "Other notes" unless it is a blocker or an accessibility issue.
4. **Segment breakdown.** For each segment, tally reactions and would_use.
5. **Verdict.** Apply the first rule that matches and name it in the report:
   - **Incomplete (no verdict):** fewer than 75% of the selected personas returned. Report the themes that did come in, label them partial, and tell the user to re-run.
   - **Block:** a blocker theme hit at least max(2, n/10) personas, OR any accessibility blocker, OR the largest selected segment is majority negative
   - **Iterate:** any major-or-worse theme hit at least max(3, n/6) personas, OR any selected segment is majority negative
   - **Ship:** otherwise
6. **Recommend.** 3 to 5 changes, each tied to a theme ID. For each, give the smallest change that would resolve it.
7. **Caveats.** Say that the feedback is simulated, what the material didn't show, and which personas are missing.

Counts are a way to prioritize, not statistics. Say "9 of 14 personas," never "64% of users."

## Report template

```markdown
# Usability Panel: <change title>

**Date:** YYYY-MM-DD · **Reviewed:** <PR #/branch/spec path> · **Panel:** <selected> of 30 selected, n returned, simulated personas from docs/icp.md
**Verdict:** Ship | Iterate | Block | Incomplete (rule: <the rule that fired>)

> Simulated feedback: useful for spotting likely friction before real users see it. Not a substitute for real user testing.

## What changed (as users see it)
<change brief, 3-5 lines>

## Who was on the panel
- Included: <groups and why>
- Excluded: <groups and why>
- Screenshots: <source (local :<port> / preview URL / simulator / user-supplied) or "none: <reason>">; revision verified: yes | unverified

## Top themes
| # | Theme | Personas | Segments | Worst severity |
|---|---|---|---|---|
| T1 | ... | 9/n (P02, P05, ...) | S1, S3 | blocker |

### T1: <theme>
<2-3 sentences on what goes wrong and where.>
> "<quote>" (P05, <segment>)
> "<quote>" (P18, <segment>)

## What landed well
- <positive theme>: k/n, <segments>

## Segment breakdown
| Segment | n | Positive | Neutral | Negative | None | Would use (Y/M/N) |
|---|---|---|---|---|---|---|

## Recommendations
1. **(T1)** <smallest change>
2. ...

## Other notes
- <single-persona observations worth a glance>

## Caveats
- <material gaps, missing personas, no screenshots, etc.>
```
