# 路径与输出

跑 `batch`、核对输出目录或 Markdown 格式时读本文。

## 批量抓取

```bash
python scripts/zhihu.py batch <列表文件> [输出目录] [图片目录]
```

| 参数 | 说明 |
|------|------|
| **列表文件** | `zhihu.py collection` 等产出的 JSON |
| **输出目录** | 可选；省略时默认为 **`{workspace}/zhihu_articles_{collectionId}/`** |
| **图片目录** | 可选；省略时默认为 **`{输出目录}/images/`** |
| **`--delay N`** | 基准间隔（秒）；实际为 **N ± jitter** 的均匀随机 |
| **`--delay-jitter N`** | 随机偏移（秒）；默认 0.7。配置项 `batch.delay` / `batch.delay_jitter` |

```
zhihu_articles_{collectionId}/
├── _progress.json
├── images/
├── 0001_文章标题.md
└── ...
```

中断后重新运行同一条 `batch` 即可续跑（已完成 URL 在 `_progress.json`）。

## 单篇文章格式

YAML frontmatter：`title`、`author`、`source`、`url`、`voteup`、`images` 等。正文为 Markdown；图片引用指向本地 **`images/`**。

```markdown
---
title: "文章标题"
author: "作者"
source: zhihu
url: "https://..."
voteup: 123
images: 5
---

# 文章标题

> 作者: xxx | 原文: [知乎链接](https://...)

正文...
```

## 工作区持久化文件

未设置 **`ZHIHU_WORKSPACE`** 时，`{workspace}` 为技能根目录下的 **`zhihu-fetch-workspace/`**。

| 用途 | 路径 |
|------|------|
| Cookie | `{workspace}/zhihu_cookies.json` |
| URL 增量索引 | `{workspace}/zhihu_url_index.json` |
| 当次 run 摘要 | `{workspace}/zhihu_run_summary.json` |
| Playwright 用户数据 | `{workspace}/chrome_user_data/` |
| 本机抓取上限覆盖 | `{workspace}/zhihu_fetch_config.json` |
| 默认文章目录 | `{workspace}/zhihu_articles_{collectionId}/` |
| 默认图片目录 | `{文章输出目录}/images/` |
