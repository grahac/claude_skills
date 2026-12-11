# usability-panel gotchas

## Personas converge into agreement

LLM personas tend to drift toward polite, similar feedback. If more than about 80% of a segment gives the same reaction, re-read their blocks. If they read like copies, re-run that segment and stress the "let personas disagree" instruction. Generic praise ("clean and intuitive!") with no specific details is a sign of this.

## The panel reviews code instead of the experience

If frictions mention function names, schemas, or "the implementation," the change brief leaked implementation detail. Rewrite the brief in user terms and re-run. Personas can't see code.

## Feedback on a change with no visible UI

Refactors, infra, and background jobs give the panel nothing real to react to, so it makes things up. Stop at Step 3 and say there is no user-visible change.

## Made-up UI

Without screenshots, personas fill gaps with imagined screens. The "unclear from material" rule covers this. If a theme depends on a UI detail that isn't in the brief or screenshots, move it to caveats instead of ranking it.

## Stale panel

Someone edited `docs/icp.md` but `personas.md` still reflects the old version. The `icp_sha` check in Step 2 catches this. Never skip it.

## Counts read as statistics

"9/14" means "a theme worth fixing," not "64% of users will churn." Keep the wording in persona counts.

## Screenshotting the wrong checkout

Common dev ports (3000, 4000, 5173, 8000) are often taken by another project's server, or by another worktree of this repo on a different branch. A server can also run from the right repo but the wrong commit (a checkout on `main` while reviewing a PR). The checkout and revision checks in `capture-ui.md` exist for this. A screenshot of the wrong branch makes the whole panel react to the wrong UI.

## Panel narrowed too far

Picking only the obvious segment misses side effects, like existing users whose familiar flow moved. When in doubt, include the group. The 8-persona floor and the "Who was on the panel" section are there so this is visible.
