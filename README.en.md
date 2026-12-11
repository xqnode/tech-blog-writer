# tech-blog-writer (`/blog-writer`)

[简体中文](README.md) | English

[![CI](https://github.com/xqnode/tech-blog-writer/actions/workflows/ci.yml/badge.svg)](https://github.com/xqnode/tech-blog-writer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-22C55E?style=flat-square)](LICENSE)
[![Dependencies: 0 (stdlib)](https://img.shields.io/badge/dependencies-0%20%28stdlib%29-38BDF8?style=flat-square)](#standalone-cli-usage)
[![Rules: 12 Checks](https://img.shields.io/badge/linter-12%20rules-F59E0B?style=flat-square)](#12-zero-token-mechanical-lint-rules)
[![Python: 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square)](#quick-install)

An open-source **Agent Skill (`SKILL.md`)** and **zero-dependency Python Markdown linter (`check_blog.py`)** for writing, rewriting, and reviewing **human-sounding Chinese technical blog posts** across **WeChat Official Accounts, Juejin, Bilibili Columns, and Zhihu**.

Instead of relying on vague "sound more natural" prompts, `tech-blog-writer` combines strict anti-AI-slop editorial rules with a deterministic, zero-token Python linter to catch em-dashes, tour-guide openings, buzzwords, fake scenarios, and cross-platform copy-paste leaks before publishing.

## Quick Install

> Prerequisites: Any AI coding agent that supports Agent Skills. Having **Python 3.10+** (standard library only — no `pip install`) enables automated zero-token linting via `scripts/check_blog.py`; without Python, the editorial rules in `SKILL.md` still work.

### Option 1: Let Your AI Coding Agent Install It (Recommended)

Copy and send this prompt to Claude Code, Cursor, Codex CLI, Antigravity, Trae, or WorkBuddy:

```text
Please install the Agent Skill: https://github.com/xqnode/tech-blog-writer
Then tell me how to use it.
```

### Option 2: Install via Agent Skills CLI

Install globally via [Agent Skills CLI](https://skills.sh) (requires Node.js; drop `-g` to install only for the current project):

```bash
npx skills add xqnode/tech-blog-writer -g
```

## How to Use After Installing

### 1. Open Your Draft or Repo and Trigger It

1. Open the directory containing your Markdown draft (or the code repository you want to write about) in your AI coding client.
2. Type `/blog-writer` in chat; if your client does not autocomplete slash commands, send plain language such as `"Use blog-writer to remove AI slop from this Juejin draft"`.
3. **How to confirm it is active:** if you send only `/blog-writer`, the agent asks for your target platform (`wechat` / `juejin` / `bilibili` / `zhihu`) and article type (Type A project launch vs. Type B technical deep-dive/postmortem). When you provide a draft or repo, it diagnoses or applies minimal-diff edits and automatically runs `check_blog.py` before delivering (0 `ERROR` findings).

### 2. Copy-Paste Starter Prompts (Pick Your Scenario)

**Scenario A: Minimal-Diff Anti-AI-Slop Rewrite (Recommended)**

```text
/blog-writer Rewrite draft.md for Juejin (Type B technical postmortem) with minimal-diff anti-AI-slop edits. Keep my real numbers, mark missing details with [待补], and run check_blog.py when done.
```

**Scenario B: Diagnose Issues First Without Rewriting**

```text
/blog-writer Diagnose this WeChat draft first—flag opening issues, AI-slop phrasing, and long mobile paragraphs with concrete fixes, without rewriting the full post yet.
```

**Scenario C: Draft a Solo Project Launch Post from Code & PRs (Type A)**

```text
/blog-writer Draft a WeChat project launch post (Type A, first-person "我") based on this repo's README and recent key PRs. Deep-dive into one core engineering problem and keep the ending CTA restrained.
```

**Scenario D: Adapt a WeChat Post for Juejin / Zhihu / Bilibili (Strip Leaks)**

```text
/blog-writer Adapt wechat-post.md for Juejin and Zhihu: strip all WeChat-only CTAs, tighten the title and opening, and verify it passes check_blog.py --platform juejin --strict.
```

### 3. What Happens Next

| Mode | When It Runs | What You Experience |
| :--- | :--- | :--- |
| **Rewrite / Edit Mode (Priority)** | You provide notes, code, PRs, or an existing draft | Preserves real facts, numbers, and natural sentences with minimal diffs; inserts explicit `[待补具体报错/数据]` placeholders instead of fabricating details. |
| **Draft / Diagnose Mode** | Drafting from scratch, or asking to diagnose first | Confirms target platform and Type A/B positioning; diagnosis mode flags issues without rewriting; when material is thin, asks up to 3 targeted questions or narrows scope instead of padding length. |
| **Delivery Gate (Automatic)** | Before handing back a finished file | Runs `check_blog.py` to clear all 7 `ERROR` rules and review 5 `WARN` rules, plus checks versions, commands, metrics, and title-body consistency. |

## Real Example (Before → Linter → After)

Run the mechanical linter on the bundled AI-slop sample [examples/ai-slop-draft.md](examples/ai-slop-draft.md):

```bash
python scripts/check_blog.py examples/ai-slop-draft.md --platform juejin --type B --strict
```

Actual output (8 `ERROR` + 2 `WARN`, exit code `1`):

```text
[ERROR] L1 (opening-hard-ad): 正文前 3 段命中硬广或关注引流词，请移至文末克制收口。
[ERROR] L1 (platform-leak): juejin 平台残留微信专属提示「关注公众号」，请删除。
[ERROR] L3 (em-dash): 正文禁用破折号「——」，请改用逗号、句号或冒号自然断句。
[ERROR] L3 (tour-guide): 命中导游预告句「本文将从」，说完由头请直接进小标题或亮结论。
[ERROR] L3 (fake-scenario): 命中剧场假想句「假设你的系统」，请用真实案例或留白替代。
[WARN] L3 (reader-assumption): 疑似臆断读者背景或装随性「很多同学平时看到的」，建议删去直接陈述事实。
[ERROR] L5 (official-semicolon): 疑似公文分号排比，请拆成短句或自然列表。
[ERROR] L5 (buzzword-hook): 命中禁用黑话/营销词「赋能」，请改用平实工程表达。
[WARN] L5 (contrast-flip): 疑似翻案腔「不是简单的参数问题，而是」，如非必要技术辨析建议正面直陈。
[ERROR] L7 (platform-leak): juejin 平台残留微信专属提示「阅读原文」，请删除。
Summary: 8 error(s), 2 warning(s).
```

After rewriting with `/blog-writer` into [examples/clean-post.md](examples/clean-post.md):

```bash
python scripts/check_blog.py examples/clean-post.md --platform juejin --type B --strict
# PASS: clean-post.md (juejin, type B) - 0 issues.
```

See [examples/before-after-rewrite.md](examples/before-after-rewrite.md) for the full side-by-side rewrite on a Redis timeout postmortem.

## Why Not Generic Writing Prompts?

| Dimension | Generic Writing Prompts | Static Style Guides | `tech-blog-writer` (`/blog-writer`) |
| :--- | :--- | :--- | :--- |
| **Anti-AI-slop enforcement** | Models still drift into em-dashes, buzzwords, and "in this article we will..." | Manual proofreading misses issues | **Rules + deterministic Python linter** (`check_blog.py`, 0 dependencies, 12 rules) |
| **Editing discipline** | Rewrites healthy prose and invents fake anecdotes | No automated guardrails | **Minimal-diff editing**: preserves facts and leaves explicit `[待补]` placeholders when evidence is missing |
| **Multi-platform hygiene** | WeChat CTAs ("阅读原文", QR codes) leak into Juejin/Zhihu posts | Manual checklists | **Automatic cross-platform leak detection** for `wechat`, `juejin`, `bilibili`, and `zhihu` |
| **Personal voice** | Repetitive prompt pasting every session | Hard to maintain | **Pluggable `voice-profile.md`**: drop 2–3 real writing samples to lock your own tone |
| **Agent & CI integration** | Chat-only | Not machine-readable | `npx skills add` compatible; CLI supports `--strict` and `--json` |

## How It Works

```mermaid
flowchart TD
    U["Trigger /blog-writer (draft / code / topic + platform)"] --> P["Load optional voice-profile.md & openings-and-platforms.md"]
    P --> M{"Select Workflow"}
    M -- "Rewrite / Edit" --> E["Minimal-diff anti-AI-slop edits (keep facts, mark missing details)"]
    M -- "Draft / Diagnose" --> D["Confirm platform & Type A/B: diagnose only or draft from evidence"]
    E --> L["scripts/check_blog.py (0 deps / 12 rules / strips code & frontmatter)"]
    D --> L
    L --> C{"0 ERROR (--strict: 0 WARN)?"}
    C -- "No" --> F["Fix flagged line numbers & rule IDs locally"]
    F --> L
    C -- "Yes" --> O["Verify facts & title consistency -> Publish-ready post"]
```

### 12 Zero-Token Mechanical Lint Rules

YAML frontmatter, fenced code blocks, and inline code spans are stripped automatically. Blockquotes (`>`) are exempted from blocking prose rules, and Markdown tables are evaluated per cell for semicolon checks and exempted from mobile paragraph-length warnings to keep false positives low.

- **7 Blocking Errors (`ERROR`)**: `opening-hard-ad`, `em-dash` (`——`), `tour-guide`, `official-semicolon`, `buzzword-hook`, `fake-scenario`, `platform-leak` (WeChat artifacts on Juejin/Bilibili/Zhihu).
- **5 Advisory Warnings (`WARN`)**: `opening-we` (using "我们" in solo project launch posts), `reader-assumption`, `abstract-report-tone`, `contrast-flip`, `wechat-long-para` (>200 chars/paragraph on mobile).

## Standalone CLI Usage

Requires **Python 3.10+** with zero third-party packages (**on macOS / Linux, use `python3` if `python` is not available**). Run from the root of a cloned `tech-blog-writer` repository (or point to `scripts/check_blog.py` under your installed skills folder) — also ready for CI or pre-commit hooks:

```bash
# 1. Lint a WeChat project launch post (Type A)
python scripts/check_blog.py draft.md --platform wechat --type A

# 2. Lint a Juejin / Zhihu / Bilibili deep-dive (Type B) with zero-warning gate
python scripts/check_blog.py examples/clean-post.md --platform juejin --type B --strict

# 3. Machine-readable JSON output for CI or upstream AI agents
python scripts/check_blog.py examples/ai-slop-draft.md --platform juejin --type B --json
```

- **Key flags**: `--platform {wechat,juejin,bilibili,zhihu}` (default: `wechat`), `--type {A,B,auto}` (default: `auto`), `--strict` (exit code `1` on any `WARN`), `--json` (structured JSON output). Missing files return exit code `2`.
- **Run offline unit tests** (11 tests):

```bash
python -m unittest discover -s tests -v
```

## Custom Voice Profile (Optional)

Copy `references/voice-profile.example.md` to `references/voice-profile.md` and paste 2–3 samples of your own writing so the skill mirrors your natural voice. It is gitignored inside a cloned `tech-blog-writer` repo; if you place it inside your own project repository, add it to that repo's `.gitignore`.

## What It Is NOT For

- Not designed for internal API specs, academic papers, textbook tutorials, or spoken video scripts.
- Does not replace factual verification: `check_blog.py` catches stylistic and formatting defects, while versions, benchmarks, and runnable code must still be verified against real evidence.

## Repository Layout

```text
tech-blog-writer/
├── SKILL.md                             # Main Agent Skill instructions (/blog-writer)
├── references/
│   ├── openings-and-platforms.md        # Soft CTA templates & 4-platform formatting checklist
│   └── voice-profile.example.md         # Optional personal voice profile template
├── scripts/
│   └── check_blog.py                    # Zero-dependency Python linter CLI (--strict / --json)
├── tests/
│   └── test_check_blog.py               # Offline unittest suite (11 tests)
├── examples/
│   ├── ai-slop-draft.md                 # Negative sample (typical AI-slop draft)
│   ├── clean-post.md                    # Positive sample (0-issue clean post)
│   └── before-after-rewrite.md          # Full before/after comparison
├── llms.txt                             # Machine-readable index for AI retrieval / RAG
├── README.md                            # 简体中文说明
└── LICENSE                              # MIT
```

## License

[MIT](LICENSE)
