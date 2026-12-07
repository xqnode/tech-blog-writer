# 改稿前后真实对照（掘金 / B 类技术复盘）

下面展示同一篇「Redis 连接池偶发超时排查」初稿，在 `check_blog.py` 机械体检 + `blog-writer` 最小改动前后的变化。

---

## Before：典型 AI 味初稿

```markdown
关注公众号后台回复「Redis」领取完整调优手册！

很多同学平时看到的 Redis 排查文章，基本都是泛泛而谈——今天我们彻底拆解这个问题。假设你的系统每天有十万并发，突然开始报连接超时，怎么办？本文将从连接池原理、超时参数和线上复盘三个方面展开探讨。

一是连接池配置过小；二是长耗时命令阻塞；三是客户端未正确释放连接。这不是简单的参数问题，而是架构治理能力缺失，我们需要全面赋能底层稳定性。

完整源码请点击左下角阅读原文获取。
```

### `check_blog.py` 实跑诊断

```bash
python scripts/check_blog.py examples/ai-slop-draft.md --platform juejin --type B --strict
```

命中 8 个 `ERROR` + 2 个 `WARN`（退出码 `1`）：
- `opening-hard-ad`：正文前 3 段硬广引流
- `platform-leak`（L1 & L7）：掘金稿件残留微信词（「关注公众号」「阅读原文」）
- `em-dash`：正文破折号 `——`
- `tour-guide`：导游预告句（「本文将从」）
- `fake-scenario`：剧场假想句（「假设你的系统」）
- `reader-assumption`：臆断读者背景（「很多同学平时看到的」）
- `official-semicolon`：公文分号排比（「一是……；二是……；三是……」）
- `buzzword-hook`：空泛黑话（「赋能」）
- `contrast-flip`：空转翻案腔（「不是简单的参数问题，而是」）

---

## After：用 `blog-writer` 改写后的同行聊天体（`examples/clean-post.md`）

直接跑 `python scripts/check_blog.py examples/clean-post.md --platform juejin --type B --strict`：

```text
PASS: clean-post.md (juejin, type B) - 0 issues.
```

完整成稿见 [clean-post.md](clean-post.md)。
