# tech-blog-writer (`/blog-writer`)

简体中文 | [English](README.en.md)

[![CI](https://github.com/xqnode/tech-blog-writer/actions/workflows/ci.yml/badge.svg)](https://github.com/xqnode/tech-blog-writer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-22C55E?style=flat-square)](LICENSE)
[![Dependencies: 0 (stdlib)](https://img.shields.io/badge/dependencies-0%20%28stdlib%29-38BDF8?style=flat-square)](#独立-cli-用法)
[![Rules: 12 Checks](https://img.shields.io/badge/linter-12%20rules-F59E0B?style=flat-square)](#12-条-0-token-机械体检规则)
[![Python: 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square)](#快速安装)

面向中文技术作者的开源 **Agent Skill（`SKILL.md`）+ 0 依赖 Python 机械体检器（`check_blog.py`）**，用于撰写、改写与审校**微信公众号、掘金、B 站专栏、知乎**技术博文。

一句话定位：**把「官方周报腔 / AI 味套话 / 跨平台漏删残留」挡在发布前，写出「信息密度用书面的、句式节奏用聊天的」同行聊天体技术文章。**

## 快速安装

> 前置环境：安装到支持 Agent Skills 的 AI 编程工具即可使用；本机安装 **Python 3.10+**（零第三方依赖）后可自动运行 0 Token 机械体检脚本（`check_blog.py`），无 Python 时仍可按 `SKILL.md` 的写作与审改规范工作。

### 方式 1：让 AI 助手自动安装（推荐）

直接复制下面这段话发给 Claude Code、Cursor、Codex CLI、Antigravity、Trae 或 WorkBuddy：

```text
请帮我安装 Agent Skill：https://github.com/xqnode/tech-blog-writer
然后告诉我怎么使用。
```

### 方式 2：一行命令安装

通过 [Agent Skills CLI](https://skills.sh) 全局安装（需本机已装 Node.js；去掉 `-g` 则仅对当前项目生效）：

```bash
npx skills add xqnode/tech-blog-writer -g
```

## 装完之后怎么用

### 1. 打开稿件或项目并触发

1. 用你的 AI 编程工具打开存放 Markdown 草稿的目录，或直接打开准备写技术文章的代码仓库。
2. 在对话窗口输入 `/blog-writer` 触发；如果你的客户端不支持 `/` 补全，直接发自然语言（例如「用 `blog-writer` 帮我把这篇掘金初稿去一下 AI 味」）同样生效。
3. **确认安装生效**：如果只发了 `/blog-writer`，AI 会先向你确认首发平台（微信公众号 / 掘金 / B 站专栏 / 知乎）与文章类型（A 类项目发布推介 / B 类踩坑复盘与技术拆解）；如果你直接给初稿或仓库，AI 会先诊断或按最小改动改稿，并在收尾自动运行 `check_blog.py` 汇报体检结果（清零全部 `ERROR`）。

### 2. 直接复制一条开场指令（按场景选）

**场景 A：给初稿去 AI 味、最小改动精修（整理 / 改写模式，推荐）**

```text
/blog-writer 帮我按「掘金 / B 类技术复盘」改一下 draft.md，遵循最小改动原则去 AI 味，保留我的真实数据，缺具体细节的地方用 [待补] 标出来，改完跑一遍 check_blog.py。
```

**场景 B：先做硬伤诊断，不要直接重写全文（先诊断模式）**

```text
/blog-writer 先诊断一下这篇公众号文章初稿的开头、AI 味表达和手机端分段问题，只列具体病灶和改法，先不要重写全文。
```

**场景 C：基于代码仓库或 PR，起草个人项目发布稿（A 类）**

```text
/blog-writer 结合当前仓库的 README 和最近几个关键 PR，帮我起草一篇面向公众号的开源项目发布稿（A 类），第一人称「我」，重点拆 1 个最硬的工程问题，文末克制收口。
```

**场景 D：把公众号文章适配到掘金 / 知乎 / B 站专栏（跨平台清残留）**

```text
/blog-writer 把 wechat-post.md 适配改版成掘金和知乎可直接发的版本，清掉所有公众号引导语，调整标题和开头，最后用 --platform juejin --strict 体检通过。
```

### 3. 触发后的工作节奏

| 使用模式 | 什么时候走它 | 你会经历什么 |
| :--- | :--- | :--- |
| **整理 / 改写模式（优先）** | 你已经提供了口述、代码、PR 或文章初稿 | 忠实保留真实事实、数据与边界，只动病灶不乱改原本顺畅的人话；缺真实细节时留 `[待补具体报错/数据]` 绝不瞎编。 |
| **起草 / 诊断模式** | 从零起草，或明确要求「先诊断不重写」 | 先确认首发平台与 A/B 类文章定位；要求先诊断时只指硬伤不重写全文；材料不足时先查公开资料或一次追问（最多 3 问），不硬凑长文。 |
| **交付快检（自动收口）** | 稿件落盘后交付前 | 自动运行 `check_blog.py` 清零全部 7 类 `ERROR` 并逐条复核 5 类 `WARN`，同步核对版本、命令、指标口径与标题人设一致性。 |

## 30 秒看真实效果（Before → Linter → After）

直接对仓内自带的典型 AI 味初稿 [examples/ai-slop-draft.md](examples/ai-slop-draft.md) 运行机械体检：

```bash
python scripts/check_blog.py examples/ai-slop-draft.md --platform juejin --type B --strict
```

实际输出（8 个 `ERROR` + 2 个 `WARN`，退出码 `1`）：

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

用 `/blog-writer` 改写为同行聊天体成稿 [examples/clean-post.md](examples/clean-post.md) 后复检：

```bash
python scripts/check_blog.py examples/clean-post.md --platform juejin --type B --strict
# PASS: clean-post.md (juejin, type B) - 0 issues.
```

完整前后对比见 [examples/before-after-rewrite.md](examples/before-after-rewrite.md)。

## 为什么不用普通写作 Prompt？

| 维度 | 普通写作 Prompt | 纯规范文档 | `tech-blog-writer` (`/blog-writer`) |
| :--- | :--- | :--- | :--- |
| **去 AI 味执行力** | 口头要求「自然一点」，大模型依然频繁输出破折号、导游句和排比 | 靠人工逐行肉眼扫，极易漏网 | **规则 + 确定性脚本双保险**：内置 `check_blog.py`（0 Token、0 依赖）自动拦截 12 类 AI 味与排版硬伤 |
| **改稿边界** | 动不动把原本顺畅的段落全部重写，丢失真实细节 | 无自动化辅助 | **最小改动原则**：只修病灶、保留真实数据与正常设问，缺素材留 `[待补具体报错/数据]` 不瞎编 |
| **多平台适配** | 公众号搬掘金/知乎常漏删「阅读原文」「长按二维码」 | 手动对照清单检查 | **内置跨平台残留拦截**（`wechat` / `juejin` / `bilibili` / `zhihu`）+ 手机端超长段预警 |
| **个人声线复用** | 每次都要重复粘贴长篇人设 | 难以统一 | **可插拔 `voice-profile.md`**：贴入 2~3 段历史真声样文即可对齐你的个人文风 |
| **Agent / CI 集成** | 仅限对话窗口 | 无法接入流水线 | 支持 `npx skills add` 跨宿主安装，CLI 支持 `--strict` 与 `--json` 结构化输出 |

## 工作原理

```mermaid
flowchart TD
    U["用户触发 /blog-writer（初稿 / 代码 / 选题 + 目标平台）"] --> P["加载可选 voice-profile.md 与 openings-and-platforms.md"]
    P --> M{"选择工作模式"}
    M -- "整理 / 改写模式" --> E["最小改动去 AI 味（保留真实数据，缺细节留待补占位）"]
    M -- "起草 / 诊断模式" --> D["确认平台与 A/B 类：仅诊断硬伤，或基于实据起草正文"]
    E --> L["scripts/check_blog.py（0 依赖 / 12 条规则 / 自动剥离代码与 Frontmatter）"]
    D --> L
    L --> C{"清零 ERROR（--strict 清零 WARN）?"}
    C -- "否" --> F["定位行号与规则 ID 局部返修"]
    F --> L
    C -- "是" --> O["核对事实口径与标题一致性 → 可发布成稿"]
```

### 12 条 0 Token 机械体检规则

脚本自动剥离 YAML Frontmatter、围栏代码块（```` ``` ````）与行内代码（`` ` ``）；引用块（`>`）豁免正文阻断规则，表格按单元格拆分检查分号排比并豁免手机端长段预警，减少误报。

| 级别 | 规则 ID | 检测内容 | 改法建议 |
| :--- | :--- | :--- | :--- |
| `ERROR` | `opening-hard-ad` | 正文前 3 段出现「关注公众号 / 后台回复 / 扫码领取」等硬广 | 移至文末 3 句内克制收口 |
| `ERROR` | `em-dash` | 正文破折号 `——`（AI 味高频特征） | 改用逗号、句号或冒号自然断句 |
| `ERROR` | `tour-guide` | 「本文将从……」「下面聊聊以下……」等导游预告句 | 说完由头直接进小标题或亮结论 |
| `ERROR` | `official-semicolon` | 单句 ≥2 个分号或「一是……；二是……」公文排比 | 拆成短句或自然列表 |
| `ERROR` | `buzzword-hook` | 「赋能 / 降维打击 / 封神 / 家人们 / 发车！」等黑话与油腻口语 | 改用平实工程表达 |
| `ERROR` | `fake-scenario` | 「假设你的系统……」「想象一下你……」等剧场假想 | 用真实报错/指标或 `[待补]` 留白替代 |
| `ERROR` | `platform-leak` | `juejin` / `bilibili` / `zhihu` 稿件残留「阅读原文 / 长按二维码 / 2.35:1」 | 删除微信专属文案 |
| `WARN` | `opening-we` | A 类项目发布开头出现「我们」 | 个人开发者视角确认是否改为「我」 |
| `WARN` | `reader-assumption` | 「很多同学平时看到的」「但凡正经一点」等臆断读者语 | 删去铺垫直接陈述事实 |
| `WARN` | `abstract-report-tone` | 「这类诉求」「这一趋势表明」等周报/研报抽象汇总语 | 改用具体动作或直白口语 |
| `WARN` | `contrast-flip` | 「不是 A，而是 B」空转翻案腔 | 非必要技术辨析改为正面直陈 |
| `WARN` | `wechat-long-para` | 微信公众号单段超过 200 字 | 按语义拆段提升手机端扫读体验 |

## 独立 CLI 用法

如果你希望不经过 AI 对话、单独运行机械体检或接入 CI / Pre-commit，仅需 **Python 3.10+**，零第三方依赖（**macOS / Linux 如无 `python` 命令请改用 `python3`**）。克隆本仓后在**本仓根目录**执行（若已通过方式 1/2 安装，也可替换为对应 skills 目录下的 `scripts/check_blog.py` 路径）：

```bash
# 1. 检查公众号项目发布稿（A 类）
python scripts/check_blog.py draft.md --platform wechat --type A

# 2. 检查掘金/知乎/B站技术复盘稿（B 类），严格模式零警告放行
python scripts/check_blog.py draft.md --platform juejin --type B --strict

# 3. 输出结构化 JSON（供 Agent 或 CI 脚本消费）
python scripts/check_blog.py draft.md --platform zhihu --type auto --json
```

- **核心参数**：`--platform {wechat,juejin,bilibili,zhihu}`（默认 `wechat`）、`--type {A,B,auto}`（默认 `auto`，根据开头自动识别 A 类项目发布）、`--strict`（存在 `WARN` 也返回非零退出码 `1`）、`--json`（输出结构化 JSON）。文件不存在时返回退出码 `2`。
- **运行离线单元测试**（11 条用例）：

```bash
python -m unittest discover -s tests -v
```

## 自定义你的个人声线（可选）

不想文章写成千篇一律的通用风格？复制模板并在本地填入 2~3 段你自己的真实样文：

```bash
cp references/voice-profile.example.md references/voice-profile.md
```

在本仓克隆目录下，`references/voice-profile.md` 已列入 `.gitignore`，不会被意外提交；若将其放在你自己的项目仓库中，请手动添加到该项目的 `.gitignore`。Agent 每次写作会自动对齐你的书面真声与禁用词。

## 适用边界（What it is NOT for）

- **不适合**：内部 API 规范文档、严谨学术论文、教材式从零讲义、或需要大量口播语气词的纯视频脚本。
- **不会替代事实核查**：`check_blog.py` 只抓高频表达与排版病灶，版本号、压测口径与代码可运行性仍需作者与主控 Agent 核验实据。

## 仓库结构

```text
tech-blog-writer/
├── SKILL.md                             # Agent Skill 主指令（支持 /blog-writer）
├── references/
│   ├── openings-and-platforms.md        # 软转化收口模板与 4 平台适配表
│   └── voice-profile.example.md         # 可选：自定义作者声线模板
├── scripts/
│   └── check_blog.py                    # 0 依赖 Python 机械体检 CLI（--strict / --json）
├── tests/
│   └── test_check_blog.py               # 离线单元测试（11 条用例）
├── examples/
│   ├── ai-slop-draft.md                 # 反面样例（典型 AI 味初稿）
│   ├── clean-post.md                    # 正面样例（0 问题同行聊天体成稿）
│   └── before-after-rewrite.md          # 改稿前后完整对照
├── llms.txt                             # 面向 AI 检索与 RAG 的机器可读索引
├── README.en.md                         # English documentation
└── LICENSE                              # MIT
```

## License

[MIT](LICENSE)
