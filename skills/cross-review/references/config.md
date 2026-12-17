# Cross-review configuration

Config path: `~/.config/cross-review/config.json` (created optional; built-in defaults apply
when absent). State/artifacts: `~/.local/state/cross-review/<timestamp>/`.

## Shape

```json
{
  "timeout_min": 45,
  "depth": "auto",
  "default": "ds",
  "models": {
    "ds":    {"match": "deepseek", "provider": "pi",     "thinking": "high"},
    "sol":   {"match": "sol",      "provider": "codex",  "thinking": "high"},
    "opus":  {"match": "opus",     "provider": "claude", "thinking": "high"},
    "fable": {"match": "fable",    "provider": "claude", "thinking": "high"},
    "astra": {"match": "astra",    "provider": "codex",  "thinking": "high"}
  }
}
```

- `models` keys are alias names (what you type positionally or as `--model`).
- **Tracking alias:** `match` is a case-insensitive substring of a Paseo model id.
  Candidates are drawn from `provider` when that provider has a match, otherwise from all
  available providers; `-background` and `-free` ids are skipped; the highest numeric version
  wins (`gpt-6.2-sol` > `gpt-6.1-sol`, `…-flash-1214` > `…-flash`; catalog order breaks ties).
- **Pinned alias:** omit `match` and give exact ids:
  `"frozen": {"provider": "codex", "model": "gpt-6.2-sol", "thinking": "high"}`.
- `thinking` on a tracking alias is a preference: if the newly picked model does not offer
  it, the model's default thinking is used. On a pinned alias it is passed as given.
- `default` is the alias used with no model argument. If its resolved model equals the author
  model (from `PASEO_AGENT_ID`), the next configured alias that differs is used instead.
- `timeout_min` (default 45) is the per-run timeout; `depth` is `auto` or `full` (passed to
  `ce-code-review` as `depth:full` when `full`).

## Built-in aliases

Regardless of config, these names map to the alias keys: `ds`/`deepseek`/`deep-sea` →
`ds`, `sol`/`seoul`/`soul` → `sol`, plus `opus`, `fable`, `astra`. Any Paseo model id,
`provider/model[:thinking]`, or unambiguous fragment (e.g. `flash1214`) also works without
config. `cross-review --list` prints the live resolution.

## Requirements

- Paseo CLI and a running daemon (`paseo provider ls` succeeds) — provides the model catalog
  and launches the fresh review agent.
- `git` (returns the repo root / current branch) and `gh` (finds the latest PR when no target
  is passed).
- The `ce-code-review` skill installed for the reviewer's harness (pi: `/skill:ce-code-review`,
  Claude/Codex: `/ce-code-review`), because the spawned agent runs it in `mode:agent`.
