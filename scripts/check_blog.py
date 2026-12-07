#!/usr/bin/env python3
"""0-Token mechanical linter for public Chinese tech blog posts (blog-writer)."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
HEADING_RE = re.compile(r"^\s*#{1,6}\s+")
H2_RE = re.compile(r"^\s*##\s+")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
BLOCKQUOTE_RE = re.compile(r"^\s*>")

TOUR_GUIDE_RE = re.compile(
    r"(本文将(?:从|带|围绕|介绍|探讨|重点)|本文主要(?:介绍|讲解|探讨)"
    r"|下面(?:我们)?(?:聊聊|看看|介绍)以下|接下来(?:我们)?(?:将从|从|带大家|看看以下))"
)

BUZZWORD_RE = re.compile(
    r"(封神|破除仰望恐惧|求职闭环|降维打击|买完即拿的确定性|无脑入手|早用早享受"
    r"|家人们|搬好小凳子|不多\s*BB|发车！|赋能)"
)

FAKE_SCENARIO_RE = re.compile(
    r"(假设你的系统|想象一下你|你是不是也在面试时心虚)"
)

OPENING_AD_RE = re.compile(
    r"(回复[「“\"']|关注公众号|扫码领取|加我?微信|后台回复|点击下方)"
)

PLATFORM_WECHAT_LEAK_RE = re.compile(
    r"(阅读原文|长按二维码|识别二维码|关注公众号|建议摘要|封面/转发图|2\.35:1)"
)

READER_ASSUMPTION_RE = re.compile(
    r"(很多(?:同学|人)平时看到的|大多数人平时看到的|但凡你要做个正经|正经一点的|压根)"
)

ABSTRACT_REPORT_TONE_RE = re.compile(
    r"(这类(?:诉求|需求|现象|场景)|这一(?:现象|趋势)(?:表明|说明))"
)

CONTRAST_FLIP_RE = re.compile(
    r"(?:不是|并非|不在于|与其说)[^，。！？\n]{1,20}[，]?(?:而是|而在于|不如说)"
)

IMAGE_LINE_RE = re.compile(r"^!\[.*?\]\(.*?\)$")
HR_LINE_RE = re.compile(r"^[-*_]{3,}$")
TABLE_LINE_RE = re.compile(r"^\|")
LIST_LINE_RE = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+")
WECHAT_MAX_PARA_CHARS = 200

PROJECT_PUBLISH_HINT_RE = re.compile(r"(完结|实战项目|开源项目|新项目)")
OFFICIAL_ENUM_RE = re.compile(r"(一是|二是|三是|第一，|第二，)")


@dataclass(frozen=True)
class Finding:
    severity: str  # "ERROR" or "WARN"
    rule: str
    line: int
    message: str


def strip_frontmatter_and_code(lines: list[str]) -> list[str]:
    """Replace YAML frontmatter and fenced code block lines with empty strings."""
    cleaned: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    idx = 0
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                cleaned.extend([""] * (j + 1))
                idx = j + 1
                break

    for i in range(idx, len(lines)):
        line = lines[i]
        m = FENCE_RE.match(line)
        if m:
            token = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = token[0]
                fence_len = len(token)
            elif token[0] == fence_char and len(token) >= fence_len:
                in_fence = False
                fence_char = ""
                fence_len = 0
            cleaned.append("")
            continue
        cleaned.append("" if in_fence else line)
    return cleaned


def lint_markdown(
    text: str,
    *,
    platform: str = "wechat",
    article_type: str = "auto",
) -> list[Finding]:
    raw_lines = text.splitlines()
    prose_lines = strip_frontmatter_and_code(raw_lines)
    findings: list[Finding] = []

    first_h2_idx = len(prose_lines)
    for i, line in enumerate(prose_lines):
        if H2_RE.match(line):
            first_h2_idx = i
            break

    opening_prose_count = 0
    opening_text_parts: list[str] = []

    for i, raw_line in enumerate(prose_lines):
        lineno = i + 1
        stripped = raw_line.strip()
        if not stripped:
            continue

        no_inline_code = INLINE_CODE_RE.sub("", stripped)
        is_heading = bool(HEADING_RE.match(stripped))
        is_quote = bool(BLOCKQUOTE_RE.match(stripped))
        is_image_or_hr = bool(IMAGE_LINE_RE.match(stripped) or HR_LINE_RE.match(stripped))
        is_table = bool(TABLE_LINE_RE.match(stripped))
        is_list = bool(LIST_LINE_RE.match(stripped))

        if not is_heading and not is_quote and not is_image_or_hr:
            opening_prose_count += 1
            if i < first_h2_idx:
                opening_text_parts.append(no_inline_code)

        if (not is_heading and not is_image_or_hr) and (
            opening_prose_count <= 3 and OPENING_AD_RE.search(no_inline_code)
        ):
            findings.append(
                Finding(
                    "ERROR",
                    "opening-hard-ad",
                    lineno,
                    "正文前 3 段命中硬广或关注引流词，请移至文末克制收口。",
                )
            )

        if not is_quote:
            if "——" in no_inline_code:
                findings.append(
                    Finding(
                        "ERROR",
                        "em-dash",
                        lineno,
                        "正文禁用破折号「——」，请改用逗号、句号或冒号自然断句。",
                    )
                )

            if m := TOUR_GUIDE_RE.search(no_inline_code):
                findings.append(
                    Finding(
                        "ERROR",
                        "tour-guide",
                        lineno,
                        f"命中导游预告句「{m.group(0)}」，说完由头请直接进小标题或亮结论。",
                    )
                )

            semicolon_segments = (
                [seg for seg in no_inline_code.split("|") if seg.strip()]
                if is_table
                else [no_inline_code]
            )
            if any(
                seg.count("；") >= 2
                or (seg.count("；") >= 1 and OFFICIAL_ENUM_RE.search(seg))
                for seg in semicolon_segments
            ):
                findings.append(
                    Finding(
                        "ERROR",
                        "official-semicolon",
                        lineno,
                        "疑似公文分号排比，请拆成短句或自然列表。",
                    )
                )

            if m := BUZZWORD_RE.search(no_inline_code):
                findings.append(
                    Finding(
                        "ERROR",
                        "buzzword-hook",
                        lineno,
                        f"命中禁用黑话/营销词「{m.group(0)}」，请改用平实工程表达。",
                    )
                )

            if m := FAKE_SCENARIO_RE.search(no_inline_code):
                findings.append(
                    Finding(
                        "ERROR",
                        "fake-scenario",
                        lineno,
                        f"命中剧场假想句「{m.group(0)}」，请用真实案例或留白替代。",
                    )
                )

        if platform in {"juejin", "bilibili", "zhihu"} and (
            m := PLATFORM_WECHAT_LEAK_RE.search(no_inline_code)
        ):
                findings.append(
                    Finding(
                        "ERROR",
                        "platform-leak",
                        lineno,
                        f"{platform} 平台残留微信专属提示「{m.group(0)}」，请删除。",
                    )
                )

        if not is_quote:
            if m := READER_ASSUMPTION_RE.search(no_inline_code):
                findings.append(
                    Finding(
                        "WARN",
                        "reader-assumption",
                        lineno,
                        f"疑似臆断读者背景或装随性「{m.group(0)}」，建议删去直接陈述事实。",
                    )
                )

            if m := ABSTRACT_REPORT_TONE_RE.search(no_inline_code):
                findings.append(
                    Finding(
                        "WARN",
                        "abstract-report-tone",
                        lineno,
                        f"疑似周报/研报抽象汇总语「{m.group(0)}」，建议改用具体动作或直白口语表达。",
                    )
                )

            if not is_heading and (m := CONTRAST_FLIP_RE.search(no_inline_code)):
                findings.append(
                    Finding(
                        "WARN",
                        "contrast-flip",
                        lineno,
                        f"疑似翻案腔「{m.group(0)}」，如非必要技术辨析建议正面直陈。",
                    )
                )

            if (
                platform == "wechat"
                and not is_heading
                and not is_image_or_hr
                and not is_table
                and not is_list
                and len(stripped) > WECHAT_MAX_PARA_CHARS
            ):
                findings.append(
                    Finding(
                        "WARN",
                        "wechat-long-para",
                        lineno,
                        f"微信手机端单段达 {len(stripped)} 字（>{WECHAT_MAX_PARA_CHARS}），建议按语义拆段提升扫读体验。",
                    )
                )

    opening_joined = "\n".join(opening_text_parts)
    normalized_type = article_type.strip().lower()
    is_project_a = normalized_type == "a" or (
        normalized_type == "auto" and bool(PROJECT_PUBLISH_HINT_RE.search(opening_joined))
    )
    if is_project_a:
        for i in range(first_h2_idx):
            stripped = prose_lines[i].strip()
            if not stripped or HEADING_RE.match(stripped) or BLOCKQUOTE_RE.match(stripped):
                continue
            no_inline_code = INLINE_CODE_RE.sub("", stripped)
            if "我们" in no_inline_code:
                findings.append(
                    Finding(
                        "WARN",
                        "opening-we",
                        i + 1,
                        "A 类项目发布开头出现「我们」，个人开发者视角请确认是否应改为「我」。",
                    )
                )

    return findings


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="0-Token mechanical linter for public Chinese tech blog posts (blog-writer)."
    )
    parser.add_argument("path", type=Path, help="Path to Markdown draft")
    parser.add_argument(
        "--platform",
        choices=("wechat", "juejin", "bilibili", "zhihu"),
        default="wechat",
        help="Target publishing platform (default: wechat)",
    )
    parser.add_argument(
        "--type",
        dest="article_type",
        choices=("A", "B", "auto"),
        default="auto",
        help="Article type: A (project launch), B (topic/debug/selection), or auto (default)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat WARN findings as non-zero exit",
    )
    parser.add_argument(
        "--json",
        dest="as_json",
        action="store_true",
        help="Output structured JSON for CI pipelines and AI agents",
    )
    args = parser.parse_args(argv)

    if not args.path.is_file():
        print(f"ERROR: file not found: {args.path}", file=sys.stderr)
        return 2

    text = args.path.read_text(encoding="utf-8")
    findings = lint_markdown(
        text,
        platform=args.platform,
        article_type=args.article_type,
    )

    errors = [f for f in findings if f.severity == "ERROR"]
    warns = [f for f in findings if f.severity == "WARN"]
    passed = not errors and (not args.strict or not warns)

    if args.as_json:
        payload = {
            "file": str(args.path),
            "platform": args.platform,
            "article_type": args.article_type,
            "strict": args.strict,
            "passed": passed,
            "summary": {"errors": len(errors), "warnings": len(warns)},
            "findings": [asdict(f) for f in findings],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if passed else 1

    if not findings:
        print(f"PASS: {args.path.name} ({args.platform}, type {args.article_type}) - 0 issues.")
        return 0

    for f in findings:
        print(f"[{f.severity}] L{f.line} ({f.rule}): {f.message}")
    print(f"Summary: {len(errors)} error(s), {len(warns)} warning(s).")

    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
