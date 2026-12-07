import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from check_blog import lint_markdown, main


class TestCheckBlog(unittest.TestCase):
    def test_clean_wechat_type_a_passes(self) -> None:
        doc = """大家好，我是老陈。

今天分享一个我刚收尾的企业级 Agent 实战项目：采购审批与比价助手，后端基于 FastAPI 和 LangGraph 实现。

这个项目直接嵌进了进销存单据流里，库存低于阈值时自动发询价、拉比价表，最后在下单前停下来等人工确认。

## 一、先看传统采购单流程到底卡在哪

正文部分可以正常讨论架构细节。
"""
        findings = lint_markdown(doc, platform="wechat", article_type="A")
        self.assertEqual(findings, [])

    def test_catches_ai_opening_smells_on_type_a(self) -> None:
        doc = """大家好，我是老陈。

最近我们把一个新的企业级 Agent 实战项目完结了——赋能供应链。

很多同学平时看到的 Agent 演示，基本都是一个单独的聊天框。本文将从三个方面展开介绍。

## 一、背景
"""
        findings = lint_markdown(doc, platform="wechat", article_type="A")
        rules = {f.rule for f in findings}
        self.assertIn("em-dash", rules)
        self.assertIn("buzzword-hook", rules)
        self.assertIn("tour-guide", rules)
        self.assertIn("reader-assumption", rules)
        self.assertIn("opening-we", rules)

    def test_ignores_code_blocks_and_inline_code(self) -> None:
        doc = """---
title: 示例
---

做 AI Agent 开发时，命令里可以出现 `--flag` 或 `——`，也可以贴代码：

```python
# 这里有 —— 和 赋能 和 本文将从，不应误报
msg = "阅读原文"
```

## 一、核心实现

正文保持克制平实。
"""
        findings = lint_markdown(doc, platform="juejin", article_type="B")
        self.assertEqual(findings, [])

    def test_juejin_and_zhihu_catch_wechat_leak(self) -> None:
        doc = """做 AI Agent 开发时，直接说结论。

## 一、核心对比

完整代码请点击左下角阅读原文获取，或长按二维码查看。
"""
        for platform in ("juejin", "bilibili", "zhihu"):
            rules = [f.rule for f in lint_markdown(doc, platform=platform, article_type="B")]
            self.assertEqual(rules, ["platform-leak"], msg=f"failed for {platform}")

    def test_catches_opening_hard_ad_and_semicolon_parallel(self) -> None:
        doc = """关注公众号后台回复「资料」免费领取。

一是架构更稳；二是成本更低；三是上手更快。

## 一、正文
"""
        findings = lint_markdown(doc, platform="wechat", article_type="B")
        rules = {f.rule for f in findings}
        self.assertIn("opening-hard-ad", rules)
        self.assertIn("official-semicolon", rules)

    def test_catches_fake_scenario(self) -> None:
        doc = """假设你的系统每天有十万并发，这时候怎么办？

## 一、分析
"""
        findings = lint_markdown(doc, platform="juejin", article_type="B")
        self.assertEqual([f.rule for f in findings], ["fake-scenario"])

    def test_respects_explicit_type_b_and_auto_infers_type_a(self) -> None:
        doc = """大家好，我是老陈。

最近大家都在讨论这个开源项目，我们测了一下它的内存占用。

## 一、实测结果
"""
        self.assertEqual(lint_markdown(doc, platform="wechat", article_type="B"), [])
        auto_rules = [f.rule for f in lint_markdown(doc, platform="wechat", article_type="auto")]
        self.assertEqual(auto_rules, ["opening-we"])

    def test_exempts_quotes_and_table_cells_from_blocking_errors(self) -> None:
        doc = """大家好，我是老陈。

> 官方文档原话：系统架构——支持多种模式；配置简单；扩展灵活。

| 方案 | 优点 | 缺点 |
| :--- | :--- | :--- |
| 方案 A | 延迟低；内存小 | 实现复杂；调试难 |
"""
        self.assertEqual(lint_markdown(doc, platform="wechat", article_type="B"), [])

    def test_catches_opening_ad_in_top_quote_or_after_cover_image(self) -> None:
        doc_quote = """> 关注公众号后台回复「资料」免费领取源码。

大家好，我是老陈。
"""
        self.assertEqual(
            [f.rule for f in lint_markdown(doc_quote, platform="wechat", article_type="B")],
            ["opening-hard-ad"],
        )

        doc_cover = """# 标题

![封面](cover.png)

---

大家好，我是老陈。

关注公众号后台回复「资料」免费领取。
"""
        self.assertEqual(
            [f.rule for f in lint_markdown(doc_cover, platform="wechat", article_type="B")],
            ["opening-hard-ad"],
        )

    def test_no_false_positive_on_natural_tech_prose_and_catches_low_noise_warns(self) -> None:
        clean = """大家好，我是老陈。

这个参数在线上环境至关重要。先检查配置文件路径，再核对登录方法的返回值。

如果只想看核心思路，这篇图文已经把关键设计讲完了。简单说：库存不够时自动查供应商、发询价、做比价。
"""
        self.assertEqual(lint_markdown(clean, platform="wechat", article_type="B"), [])

        noisy = """只要出现这类诉求，手写循环就会很别扭。

这不是代码问题，而是架构选型没想清楚。

这一步压根没交给模型自己去判断。
"""
        rules = [f.rule for f in lint_markdown(noisy, platform="wechat", article_type="B")]
        self.assertEqual(rules, ["abstract-report-tone", "contrast-flip", "reader-assumption"])

    def test_cli_json_output_and_strict_exit_code(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            draft = Path(tmp) / "draft.md"
            draft.write_text(
                "只要出现这类诉求，手写循环就会很别扭。\n\n## 一、正文\n",
                encoding="utf-8",
            )

            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = main([str(draft), "--platform", "juejin", "--type", "B", "--json"])
            self.assertEqual(rc, 0)
            payload = json.loads(buf.getvalue())
            self.assertTrue(payload["passed"])
            self.assertEqual(payload["summary"], {"errors": 0, "warnings": 1})
            self.assertEqual(payload["findings"][0]["rule"], "abstract-report-tone")

            buf_strict = io.StringIO()
            with redirect_stdout(buf_strict):
                rc_strict = main(
                    [str(draft), "--platform", "juejin", "--type", "B", "--strict", "--json"]
                )
            self.assertEqual(rc_strict, 1)
            payload_strict = json.loads(buf_strict.getvalue())
            self.assertFalse(payload_strict["passed"])


if __name__ == "__main__":
    unittest.main()
