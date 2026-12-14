# 分类型命令示例

已用 `route` 识别类型后，需要完整命令行时再读本文。日常优先 `python scripts/zhihu.py route <URL>`。

## 个人历史（点赞 / 收藏）

适用于个人主页动态中的 **赞同了回答 / 赞同了文章 / 收藏了回答 / 收藏了文章**。时间采用 ISO 格式，**建议显式带时区**（如 `+08:00`）；若省略时区，默认按 **Asia/Shanghai** 解释，可用环境变量 **`ZHIHU_TIMEZONE`** 或 **`TZ`** 覆盖。

```bash
python scripts/zhihu.py history \
  https://www.zhihu.com/people/<slug> \
  2026-01-01T00:00:00+08:00 \
  /path/to/runtime/zhihu_history_2026-01-01_to_2026-04-05.json \
  --until 2026-04-05T00:00:00+08:00

python scripts/zhihu.py batch \
  /path/to/runtime/zhihu_history_2026-01-01_to_2026-04-05.json \
  /path/to/runtime/zhihu_articles_history_2026-01-01_to_2026-04-05

python scripts/zhihu.py history-obsidian \
  /path/to/runtime/zhihu_articles_history_2026-01-01_to_2026-04-05 \
  /path/to/ObsidianVault \
  .
```

历史笔记会保留：

```yaml
interaction_action: "赞同了回答"
interaction_time: 2026-03-20T10:17:57.235000+00:00
interaction_date: 2026-03-20
tags: [zhihu, 编程与开发, 赞同了回答]
```

历史列表中断时重新运行同一条命令即可续跑；加 `--fresh` 可忽略现有 checkpoint 重建。写入 Obsidian 时会扫描已有笔记的 `url` 并按 URL 更新。

## 用户专栏

适用于 `https://www.zhihu.com/people/<slug>/columns`：先列出专栏，再按栏抓文章。可用 **`--column 专栏名`** 只爬其中一个。不写条数时走配置 `column.max_columns` / `column.items_per_column`。

```bash
python scripts/zhihu.py columns https://www.zhihu.com/people/<slug>/columns
python scripts/zhihu.py columns https://www.zhihu.com/people/<slug>/columns --column 远东轶事 --per-column 2
python scripts/zhihu.py columns https://www.zhihu.com/people/<slug>/columns --list-only
python scripts/zhihu.py batch zhihu-fetch-workspace/zhihu_column_<id>.json
```

输出：`zhihu_columns_{slug}.json`（层级）+ `zhihu_column_{id}.json`（单栏，可交给 batch）。加 `--since-last` 只补尚未抓过的文章。

## 个人页文章 / 回答 / 想法

裸主页默认跑跟读包；也可以只用 `/posts`、`/answers` 与 `/pins`。文章与专栏按 URL 去重后再抓。默认上限 `people.max_articles` / `people.max_answers` / `people.max_pins`。

```bash
python scripts/zhihu.py route https://www.zhihu.com/people/<slug>
python scripts/zhihu.py follow https://www.zhihu.com/people/<slug> --no-since-last
python scripts/zhihu.py route https://www.zhihu.com/people/<slug>/posts
python scripts/zhihu.py route https://www.zhihu.com/people/<slug>/answers
python scripts/zhihu.py route https://www.zhihu.com/people/<slug>/pins
python scripts/zhihu.py posts https://www.zhihu.com/people/<slug> --kind both --since-last --min-voteup 50 --days 30
python scripts/zhihu.py batch zhihu-fetch-workspace/zhihu_posts_<slug>.json
python scripts/zhihu.py batch zhihu-fetch-workspace/zhihu_pins_<slug>.json
```

输出：`zhihu_posts_{slug}.json`、`zhihu_answers_{slug}.json`、`zhihu_pins_{slug}.json`。收藏夹里的想法也会进列表 JSON。

## 问题页回答

`https://www.zhihu.com/question/{id}`（不含 `/answer/`）默认按**赞数从高到低**取 TopN，上限 `question.max_answers`。用户说「按推荐序抓 / 按推荐序」→ `--sort recommend`；说「按高赞抓 / 按高赞」→ 默认。对用户只说排序含义。

`batch` 完成后，在对话里做多答归纳。见 `SKILL.md`「抓完回复与归纳」。

```bash
python scripts/zhihu.py route https://www.zhihu.com/question/<id> --max-items 2
python scripts/zhihu.py question https://www.zhihu.com/question/<id> --sort recommend
python scripts/zhihu.py batch zhihu-fetch-workspace/zhihu_question_<id>.json
```
