# Cross-review gotchas

- **Paseo daemon must be running.** `cross-review --list` and every run fetch the live
  catalog via `paseo provider ls` / `paseo provider models <provider>`. If Paseo is down
  the catalog is empty: aliases that track a `match` fail ("catalog is unavailable"), and
  exact/literal model ids fall back to the stdin `provider/model` path. Start Paseo, then
  retry.
- **Aliases are defined by `match`, not ids.** Each alias entry in
  `~/.config/cross-review/config.json` matches a substring of the model id, prefers its
  `provider`, excludes `-background`/`-free` variants, and picks the highest numeric version
  (`gpt-6.2-sol` > `gpt-6.1-sol`; `…-flash-1214` > `…-flash`). If no available model matches,
  the error names the alias and match; update the config or pass a model directly.
- **The default config is only a default.** Without `~/.config/cross-review/config.json`
  the built-in `ds/sol/opus/fable/astra` aliases are used. On a Paseo account that does not
  offer one of those families, that alias errors with "no available model matches"; pass a
  real model id/fragment or write your own aliases (see `references/config.md`).
- **Ambiguous fragments error instead of guessing.** `gpt` matches many models; the error
  lists them. Use a longer fragment, an exact id, or `provider/model`. The same model id
  offered by two providers (e.g. pi and opencode can both expose the same model id) is
  deduplicated by provider priority: `pi → codex → claude → opencode`, so a non-specific
  fragment resolves to pi.
- **Branch names that look like models.** `codex/my-feature-branch` is a branch, not a
  model; positional tokens count as a model only when they resolve to an available model
  (alias, catalog id, or unique fragment). `codex/gpt62sol` does resolve as
  codex + gpt62sol.
- **`--also-self` needs an author model.** The author is detected from `PASEO_AGENT_ID` (the
  Paseo agent running the skill). From a plain shell, pass `--author provider/model[:thinking]`
  or `--also-self` prints a warning and runs only the exterior review.
- **Thinking options are validated against the selected model.** Explicit `model:thinking`
  that the model doesn't offer errors with the offered list. An alias's configured thinking
  (default `high`) falls back to the new model's `defaultThinkingOptionId` if a new release
  drops it — literal ids use the model's default unless you append `:thinking`.
- **No JSON receipt / `no-json` status.** Each reviewer is asked to write its `mode:agent`
  receipt to a temp result file; fallback reads the `paseo wait` message tail and then
  `paseo logs`. If none parses, the model is marked `no-json` with a tail of its output —
  check the Paseo agent id printed on the report.
- **The review is one model, report-only.** The prompt disables CE's nested cross-model peer
  pass so the whole review is that one model, and never applies fixes. Do not edit files or
  apply findings unless the user separately asks.
- **New tab vs new workspace.** `paseo run --workspace <id>` attaches the reviewer as a top-level
  agent (a new tab) in that workspace; without a matching workspace the script falls back to
  `--cwd <repo>`, which makes Paseo create a workspace for the repo. The caller's workspace is
  used only when `PASEO_WORKSPACE_ID` is set and its `cwd` equals `--repo`; pass `--workspace`
  to override, or expect a new workspace for cross-repo reviews.
- **Paseo env stripping is intentional.** `paseo run` from inside a Paseo agent would
  otherwise create an agent-scoped child in the caller's workspace/cwd instead of the review
  repo. The script removes `PASEO_AGENT*`/`PI_*`/`CROSS_MODEL_*` markers for the child; don't
  remove that when editing.
