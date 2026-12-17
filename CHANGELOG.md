# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project uses date-based releases.

## [Unreleased]

### Added
- `cross-review` skill — run the full `ce-code-review` once with one different model in a fresh Paseo agent (new context); aliases track the latest matching Paseo model and any model id, fragment, or provider/model works directly.
- `content-hooks` skill for drafting social post openers and choosing X and LinkedIn formats.
- `voiceprint-creator` skill — one-time extraction of personal email writing voice from the last 50 sent emails (Gmail / google-mcp / Microsoft 365), with human review and calibration passes. Packages the result as an installable Claude skill called `myvoiceprint` using `skill-creator`'s scripts (with a raw `SKILL.md` fallback when skill-creator isn't installed). Output works on claude.ai, Claude Code, and Cowork.
- `product-naming` skill — generate brandable product/company names with real-time domain-availability checks and preliminary trademark guidance
- New `Writing` skills category in README and SKILLS-MAP

### Changed
- `cross-review` opens the review as a new tab in the caller's Paseo workspace when its cwd matches the repo (`--workspace <id>` overrides); otherwise it starts a workspace in the repo.
- `content-hooks` reads an installed `myvoiceprint-*` skill for the platform and follows it when writing hooks
- `hyperslide` upgraded with two-font pairing (display + body), slide entry animations with staggered children, gradient mesh backgrounds, 15px minimum body text, and WCAG AA contrast guidance
- `hyperslide` example updated to demonstrate all new design patterns

### Removed
- `granola-scoop` skill — removed from the collection

### Fixed
- `voiceprint` marketplace entry pointed at a missing `./plugins/voiceprint` path, so installing it failed

## [2026-02-25]

### Added
- `hyperslide` skill — generate polished single-file HTML presentations with scroll-snap navigation, keyboard controls, and a slide counter
- `innovate` skill — identify the single most high-leverage addition to any plan or proposal
- `website-extractor` skill — extract content, copy, and brand identity from any website into a structured document ready for rewriting
- `prompt-cache-optimizer` skill — audit Claude Code hooks and AI/LLM calls for cache-breaking patterns and produce concrete fixes
- `changelog` skill — create and maintain CHANGELOG.md following Keep a Changelog 1.1.0
- `security-audit-skills` skill — audit Claude Code configuration for security issues in skills, plugins, and hooks
- `granola-scoop` skill — extract meeting notes from Granola's local cache without an API
- `marketing-copywriter` skill — create landing page copy, emails, and ad copy
- `elixir-simplifier` skill — simplify and refactor Elixir/Phoenix/LiveView code with a focus on removing duplication

### Changed
- README reorganized into four categories: Product & Marketing, Development, Productivity, Security
- `marketing-copywriter` updated with explicit AI-pattern avoidance guidance
- `granola-scoop` renamed from `granola` for clarity

### Removed
- Compiled `.skill` binary files from version control (skills are now directory-based only)

[Unreleased]: https://github.com/grahac/claude_skills/compare/2026-02-25...HEAD
[2026-02-25]: https://github.com/grahac/claude_skills/commits/main
