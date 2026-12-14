# 写入 Obsidian

要写入个人知识库时读本文。

- **原文镜像**：`python scripts/zhihu.py obsidian <文章目录> [Vault路径]` 写入 **`{Vault}/知乎收藏/{分类}/{标题}.md`**（分类、图片、删除工作区源 md）。
- **笔记板块**：`python scripts/zhihu.py notes [Vault]` 扫描「知乎收藏」，在 Vault **并列根目录**写入 **`{Vault}/知乎笔记/{分类}/`**，并维护 `知乎笔记/作者/`、`知乎笔记/问题/` 索引。不删除、不改写镜像。已有笔记默认跳过。
- **个人历史**：`python scripts/zhihu.py history-obsidian <文章目录> <Vault路径> [.]` 写入 `{Vault}/知乎收藏/{分类}/`，按 URL 去重更新。
- **失败清单**：`python scripts/zhihu.py failures <Vault路径> <标签>:<progress.json> ...` 生成 `{Vault}/知乎收藏/抓取失败.md`。
- **Vault**：① 命令行参数；② 环境变量 **`OBSIDIAN_VAULT`**；③ 常见目录扫描。
- **分类**：优先对齐已有 **`知乎收藏/`** 子目录；否则按内容关键词；无法归类则 **「未分类」**。
