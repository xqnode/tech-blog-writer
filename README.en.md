# tech-blog-writer (`/blog-writer`)

[简体中文](README.md) | English

[![CI](https://github.com/xqnode/tech-blog-writer/actions/workflows/ci.yml/badge.svg)](https://github.com/xqnode/tech-blog-writer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-22C55E?style=flat-square)](LICENSE)
[![Dependencies: 0 (stdlib)](https://img.shields.io/badge/dependencies-0%20%28stdlib%29-38BDF8?style=flat-square)](#standalone-cli-linter)
[![Rules: 12 Checks](https://img.shields.io/badge/linter-12%20rules-F59E0B?style=flat-square)](#12-zero-token-mechanical-lint-rules)
[![Python: 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square)](#standalone-cli-linter)

An open-source **Agent Skill (`SKILL.md`)** and **zero-dependency Python Markdown linter (`check_blog.py`)** for writing, rewriting, and reviewing **human-sounding Chinese technical blog posts** across **WeChat Official Accounts, Juejin, Bilibili Columns, and Zhihu**.

Instead of relying on vague "sound more natural" prompts, `tech-blog-writer` combines strict anti-AI-slop editorial rules with a deterministic, zero-token Python linter to catch em-dashes, tour-guide openings, buzzwords, fake scenarios, and cross-platform copy-paste leaks before publishing.

## Why This Exists

| Dimension | Generic Writing Prompts | Static Style Guides | `tech-blog-writer` (`/blog-writer`) |
| :--- | :--- | :--- | :--- |
| **Anti-AI-slop enforcement** | Models still drift into em-dashes, buzzwords, and "in this article we will..." | Manual proofreading misses issues | **Rules + deterministic Python linter** (`check_blog.py`, 0 dependencies, 12 rules) |
| **Editing discipline** | Rewrites healthy prose and invents fake anecdotes | No automated guardrails | **Minimal-diff editing**: preserves facts and leaves explicit `[待补]` placeholders when evidence is missing |
| **Multi-platform hygiene** | WeChat CTAs ("阅读原文", QR codes) leak into Juejin/Zhihu posts | Manual checklists | **Automatic cross-platform leak detection** for `wechat`, `juejin`, `bilibili`, and `zhihu` |
| **Personal voice** | Repetitive prompt pasting every session | Hard to maintain | **Pluggable `voice-profile.md`**: drop 2–3 real writing samples to lock your own tone |
| **Agent & CI integration** | Chat-only | Not machine-readable | `npx skills add` compatible; CLI supports `--strict` and `--json` |

## Quick Install

### Option 1: Let Your AI Coding Agent Install It (Recommended)

Copy and send this prompt to Claude Code, Cursor, Codex CLI, Antigravity, Trae, or WorkBuddy to auto-detect your client's skills directory and install it:

```text
Install the Agent Skill from https://github.com/xqnode/tech-blog-writer.
Prefer `npx skills add xqnode/tech-blog-writer -g`; if Node.js is unavailable or the command cannot run non-interactively, clone the repo directly into the `blog-writer` folder under your current client's skills directory (keeping `SKILL.md`, `references/`, and `scripts/`) without leaving stray files in my workspace. Verify `SKILL.md` is in place and tell me how to trigger `/blog-writer`.
```

### Option 2: Install via Agent Skills CLI

Install in one command via the [Agent Skills CLI](https://skills.sh):

```bash
npx skills add xqnode/tech-blog-writer
```

Add `-g` for global availability across projects (`npx skills add xqnode/tech-blog-writer -g`).

### Option 3: Manual Clone

Clone directly into your host's skills directory:

```bash
# Codex CLI / Antigravity / DeepSeek Harness
git clone https://github.com/xqnode/tech-blog-writer.git ~/.agents/skills/blog-writer

# Claude Code
git clone https://github.com/xqnode/tech-blog-writer.git ~/.claude/skills/blog-writer
```

## Standalone CLI Linter

Requires Python 3.10+ (standard library only — no `pip install`):

```bash
# Lint a WeChat project launch post (Type A)
python scripts/check_blog.py draft.md --platform wechat --type A

# Lint a Juejin / Zhihu / Bilibili deep-dive (Type B) with zero-warning gate
python scripts/check_blog.py examples/clean-post.md --platform juejin --type B --strict

# Machine-readable JSON output for CI or upstream AI agents
python scripts/check_blog.py examples/ai-slop-draft.md --platform juejin --type B --json
```

See [examples/before-after-rewrite.md](examples/before-after-rewrite.md) for a real before/after comparison on a Redis timeout postmortem.

## 12 Zero-Token Mechanical Lint Rules

YAML frontmatter, fenced code blocks, and inline code spans are stripped automatically. Blockquotes (`>`) are exempted from blocking prose rules, and Markdown tables are evaluated per cell for semicolon checks and exempted from mobile paragraph-length warnings to keep false positives low.

- **7 Blocking Errors (`ERROR`)**: `opening-hard-ad`, `em-dash` (`——`), `tour-guide`, `official-semicolon`, `buzzword-hook`, `fake-scenario`, `platform-leak` (WeChat artifacts on Juejin/Bilibili/Zhihu).
- **5 Advisory Warnings (`WARN`)**: `opening-we` (using "我们" in solo project launch posts), `reader-assumption`, `abstract-report-tone`, `contrast-flip`, `wechat-long-para` (>200 chars/paragraph on mobile).

## Custom Voice Profile (Optional)

Copy `references/voice-profile.example.md` to `references/voice-profile.md` and paste 2–3 samples of your own writing so the skill mirrors your natural voice. It is gitignored inside a cloned `tech-blog-writer` repo; if you place it inside your own project repository, add it to that repo's `.gitignore`.

## Non-Goals

Not designed for internal API specs, academic papers, textbook tutorials, or spoken video scripts.

## License

[MIT](LICENSE)
