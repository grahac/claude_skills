---
name: usability-panel
description: Run a simulated usability panel on a change. 30 fake users derived from the product's ICP react to a PR, branch diff, or plan/spec, and a PM aggregates their feedback into ranked themes, a segment breakdown, and a ship/iterate/block verdict. Creates the project's ICP (docs/icp.md) and persona panel on first run. Use when the user asks for a usability review, user panel, persona feedback, "what would users think of this change", or invokes /usability-panel. Report-only; never edits code.
---

# Usability Panel

Simulated users from the product's ICP (a 30-person panel, narrowed to whoever would actually meet the feature) try a change, then a PM aggregates what they said. The output is a report. This skill never edits code, pushes, or starts servers.

## Arguments

`/usability-panel [target] [options]`

- **target:** blank = the current branch; a PR number or URL; or a path to a plan or spec
- `url:<base-url>`: use this URL for screenshots (it still has to pass the non-production check)
- `panel:all`: skip persona selection and use all 30
- `icp:refresh`: redraft `docs/icp.md`
- `personas:refresh`: regenerate the panel

## Files

| Path (in the target project) | Purpose | Lifetime |
|---|---|---|
| `docs/icp.md` | ICP segments with share %. Human-confirmed. | Persistent, edited by the user |
| `docs/usability-panel/personas.md` | The 30-person panel, grouped by segment | Persistent; regenerated only when the ICP changes |
| `docs/usability-panel/reviews/YYYY-MM-DD-<slug>.md` | One PM report per run | One per review |
| `docs/usability-panel/reviews/YYYY-MM-DD-<slug>/shots/` | Screenshots captured for that run (when a URL was found) | One per review |

## References (read at the step that names them)

- `references/icp-and-personas.md`: building the ICP and generating the panel
- `references/capture-ui.md`: by project type, finding a running app, server, or preview deploy, mapping changes to screens, and capturing screenshots
- `references/panelist-prompt.md`: the prompt each segment agent receives
- `references/pm-report.md`: aggregation rules, verdict rules, report template
- `gotchas.md`: known failure patterns; read once before Step 4

## Workflow

### Step 1: ICP

- `docs/icp.md` missing, or `icp:refresh` passed: follow **Build the ICP** in `references/icp-and-personas.md`. Write the draft with `status: draft`, show the user a short summary of the segments and the open questions, and **stop**. Ask in plain text whether to confirm or what to change. Do not continue until the user confirms in conversation. Then set `status: confirmed`.
- `docs/icp.md` exists with `status: draft`: show the summary and ask for confirmation the same way.
- `status: confirmed`: continue.

### Step 2: Panel

Compute `shasum -a 256 docs/icp.md`. Generate the panel per **Generate the panel** in `references/icp-and-personas.md` when any of these is true:
- `docs/usability-panel/personas.md` is missing
- `personas:refresh` was passed
- its frontmatter `icp_sha` differs from the computed hash

When regenerating an existing panel, tell the user. Reports from the old panel are no longer directly comparable.

### Step 3: Change brief

Resolve what is being reviewed:
- **Blank:** current branch against the default branch. Get the default branch from `git symbolic-ref refs/remotes/origin/HEAD`; if unset, ask the user. Diff with `git diff $(git merge-base HEAD origin/<default>)` (includes uncommitted work), plus `git log --oneline <base>..HEAD`.
- **PR number/URL:** `gh pr view <n> --json title,body,url,files` and `gh pr diff <n>`. Images embedded in the PR body count as screenshots.
- **File path:** a plan, spec, or mockup. Read it. Nothing has shipped, so the panel reacts to the described experience.

Write a **change brief** in user terms, under 300 words:
- What a user sees or does differently
- Which pages and flows, and how a user reaches them
- Exact new or changed UI copy (page text, labels, errors, emails, CLI help and output), quoted from the source or the spec
- What the material does not show (steps the panel will have to mark unclear)

Leave out implementation detail. If the change has no user-visible surface (refactor, infra, internal job), say so and stop. A panel on an invisible change produces made-up feedback.

### Step 4: Pick the panel

Not every persona would ever meet this feature. Pick the ones who would, using the brief and each persona's segment, familiarity, device, and accessibility profile:
- **Segment:** does this segment reach this flow at all? An admin billing page has nothing to do with end users.
- **Familiarity:** a signup or onboarding change goes to new users. A change to an existing flow goes to existing users first, since they notice what moved. Include new users too if the flow is also an entry point.
- **Device:** include mobile personas if the surface is reachable on mobile.
- **Accessibility:** always include the accessibility personas from the selected segments when the change touches UI.

Floor: 8 personas. If fewer than 8 qualify, use every one that does and say the panel is small. `panel:all` skips selection and uses all 30.

Record the selection as one line per included or excluded group, with the reason. The report shows it, so the user can tell when the panel was too narrow.

### Step 5: Screenshots

Follow `references/capture-ui.md`. It identifies the project type (web, mobile, desktop, CLI) and gets screenshots from what's already running. For web apps that means: an explicit `url:`, then a local server that is already running and serving the reviewed revision (native or Docker), then the PR's preview deploy for the head commit. Every URL, explicit ones included, must pass the non-production check. Never start a server, app, or simulator.

- **Captured:** screenshots go in the run's `shots/` folder.
- **Nothing to capture from:** tell the user what was checked. Ask in plain text for a URL or screenshots, for them to start the app themselves, or for "skip". With "skip", continue without screenshots and note it in the caveats.

### Step 6: Run the panel

One agent per segment that has selected personas, at most 6 (merge the smallest if there are more). Fill `references/panelist-prompt.md` for each with: the change brief, the quoted UI excerpts, screenshot paths, the segment description from `docs/icp.md`, and **only the selected personas** from that segment.

Run the segments in parallel if the runtime supports subagents. In Claude Code, launch all of them in a single message with the Agent tool (`subagent_type: general-purpose`). In Codex or another runtime with subagents, use its equivalent. Wait until every segment has returned before Step 7. If one fails, re-run that segment once. If it fails again, report the missing personas in the caveats.

Without subagents, run the segments yourself one at a time, using the filled prompt for each. Finish and record one segment's blocks before you read the next segment's personas, so the segments don't blur together. Say in the report caveats that the panel ran sequentially in one context.

### Step 7: PM synthesis

Act as the PM. Follow `references/pm-report.md`: cluster, count against the selected panel size n, rank, apply the verdict rules, and write the report to `docs/usability-panel/reviews/YYYY-MM-DD-<slug>.md`.

In chat, show only: panel size and who was excluded, the verdict and the rule that fired, the top 3 themes with persona counts, the segment that reacted worst, and the report path.

## Rules

- Label all output as simulated feedback. It finds likely friction cheaply. It does not replace testing with real users.
- Report-only. No code edits, commits, pushes, or tickets.
- Personas are fictional. Never copy real customer names, emails, or quotes into `icp.md` or `personas.md` unless the user explicitly provides that data for this purpose.
- Never start a dev server or other long-running process. Only use servers, apps, and simulators that are already running.
- Never point the panel at a production host. Read-only browsing is still traffic, and a PR's changes aren't on production anyway.
