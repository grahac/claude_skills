---
name: cross-review
description: Run the full ce-code-review with ONE different model in a fresh Paseo agent (new context) — the terminal equivalent of opening a new tab and running ce-code-review with another model. Use when the user asks for a cross-review, an outside/second-opinion code review, a review with another model (Sol, Opus, Fable, DeepSeek/DS, Astra, or any Paseo model), or after implementing a PR when a review from a different model is wanted.
---

# Cross review

Run one full `ce-code-review` with ONE external model in a fresh Paseo context.
The command is `cross-review` when it is on PATH; otherwise run this skill's bundled
copy: `python3 scripts/cross-review <args>` (paths relative to this skill directory).

Requires the Paseo CLI with a running daemon (`paseo provider ls` works), `git`, and the
GitHub CLI `gh` for `--list`-free latest-PR lookup. Model availability and thinking
options come live from Paseo (see `references/config.md` for alias configuration).

## When the user asks

Run it from inside the repository being reviewed (or pass `--repo`):

```bash
cross-review <model> <PR>      # e.g. cross-review opus 330
cross-review <PR> <model>      # same
cross-review <model>           # latest PR in the repo
cross-review                   # default model on the latest PR
```

- **Models** (positional, any order, or `--model`): aliases track the latest matching model
  from Paseo's live catalog — the built-in example aliases are `ds`/`deepseek`/`deep-sea`
  (latest DeepSeek on pi), `sol`/`seoul`/`soul` (latest gpt-*-sol on codex), `opus` (latest
  Claude Opus), `fable` (latest Claude Fable), `astra` (latest gpt-*-astra). Aliases pick up
  new model releases automatically. **Any Paseo model id** also works directly
  (`gpt-6.3-astra`, `claude-opus-5-5`, `google/gemini-2.5-pro`, …), or
  `provider/model[:thinking]`. `cross-review --list` shows where each alias currently
  resolves and every model from every available Paseo provider.
- **Loose fragments also work** when unambiguous: `flash1214` -> a model id ending in
  `flash-1214`, `gpt62sol` -> `gpt-6.2-sol`, `claudeopus55` -> `claude-opus-5-5`,
  `codex/gpt62sol`, plus `:thinking` (e.g. `flash1214:max`). Separators are ignored and a
  chunked subsequence is allowed; `-background`/`-free` variants are only matched when you
  type them. Ambiguous fragments error and list the candidates.
- An alias in `~/.config/cross-review/config.json` can be pinned instead of tracking latest
  by writing `{"provider": "codex", "model": "gpt-6.2-sol"}` for that alias. See
  `references/config.md`.
- **No model** → config default in `~/.config/cross-review/config.json` (built-in default:
  `ds`); if that equals the author model (detected from `PASEO_AGENT_ID`), it automatically
  uses the next configured model (`sol`) and says so on stderr.
- **No PR** → current branch's open PR, else most recently updated open PR in the repo, else
  the latest PR of any state.
- **Placement:** when invoked from a Paseo agent whose workspace cwd matches the repo, the
  review opens as a new tab in that existing workspace instead of creating a new workspace;
  otherwise it starts a workspace in the repo. `--workspace <id>` attaches to a chosen
  workspace explicitly.
- `--also-self` adds a fresh-context review by the author model; `--depth full` forces the
  full CE spine; `--dry-run` shows the plan without spawning; `--json` prints the receipt.

The command starts one new top-level Paseo agent in the repo, runs the CE code review
there report-only (no file edits, no nested cross-model peer pass), waits, and prints the
verdict and findings plus the Paseo agent id. Artifacts are saved under
`~/.local/state/cross-review/<timestamp>/`.

Report the review's verdict and findings back to the user. Do not apply fixes unless the
user separately asks for that. Read `gotchas.md` before changing the script or debugging a
resolution failure.
