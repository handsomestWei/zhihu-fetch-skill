---
name: zhihu-fetcher
description: "知乎收藏夹与文章内容抓取：API/Playwright 多级降级、Cookie 持久化与保活、批量正文与图片、断点续传、可选写入 Obsidian。| Zhihu collection scraping, batch article fetch, Obsidian export."
version: "2.4.0"
user-invocable: true
argument-hint: "[知乎链接：收藏夹/专栏/文章/回答/想法/问题页/个人页；或输出目录、Vault 路径]"
allowed-tools: Read, Write, Edit, Grep, Glob, Bash, WebFetch
---

# 知乎数据抓取

从知乎获取**收藏夹文章列表**与**正文 Markdown**（含图片本地化），支持写入 **Obsidian** 知识库。可视化说明见 [`README.md`](README.md)。命令均从技能根目录执行：`python scripts/zhihu.py <命令>`。

---

## 环境与约定

- **语言**：默认与用户语种一致。
- **技能根目录**：含 `SKILL.md`、`scripts/`、`config/`、`references/`。
- **工作区**：Cookie、浏览器用户数据、默认输出。**`ZHIHU_WORKSPACE`** 优先，否则技能根下 **`zhihu-fetch-workspace/`**（gitignore）。
- **依赖**：`scripts/` 下 `pip install -r requirements.txt`，并 `playwright install chromium`。

### 抓取上限

不带条数时**不会全量爬**。读取顺序：当次命令行 → 工作区配置 → 出厂配置 → 代码默认值。

| 文件 / 命令 | 作用 |
|------|------|
| [`config/zhihu_fetch_config.json`](config/zhihu_fetch_config.json) | **出厂上限**（随技能分发） |
| `{workspace}/zhihu_fetch_config.json` | **本机覆盖**；用户说「以后默认…」写这里 |
| `python scripts/zhihu.py limits` | 查看当前生效值 |
| `python scripts/zhihu.py limits --set collection.max_items=10` | 默认写入工作区 |
| `--where skill` | 改出厂配置 `config/`（改技能本身时才用） |
| `--all` 或配置 `"unlimited": true` | 取消上限 |

用户说「这次多抓一点」→ `--max-items` / `--all`。用户说「以后默认每夹 10 篇」→ 写入**工作区**配置。

默认：收藏夹最多 10 个、每夹 20 篇；专栏最多 5 个、每栏 20 篇；个人文章/回答/想法各 20 篇；问题页回答 20 条；历史/批量各 20 篇。

**增量**：`--since-last` 对照工作区 `zhihu_url_index.json`（含 `content_updated`）、已有 JSON、`_progress.json` 与 Markdown `url:`。已见且未更新则跳过；列表更新时间新于索引则标 `refresh`，`batch` 会再抓。个人「文章」默认排除已在专栏 JSON 里的 URL。

**列表过滤**：`--min-voteup N`、`--days N`、`--since ISO`。配置 `filter.min_voteup` / `filter.since_days`（`0` = 不过滤）。`max_items` 只计通过过滤且为 new/refresh 的条目。

**登录态正文**：工作区有 Cookie 时自动带上。未登录先 `python scripts/zhihu.py login` / `relogin`。

**每次 run 摘要**：写入 `{workspace}/zhihu_run_summary.json`。回复用户时读它做短收口；失败清单可用 `python scripts/zhihu.py failures`。内容归纳见下文。

### 登录

- **`python scripts/zhihu.py login`**：打开浏览器，检测到 **`z_c0`** 即可。
- 可选校验页：环境变量 **`ZHIHU_VERIFY_URL`**，或把完整 URL 当第一个参数。细节见 [references/troubleshooting.md](references/troubleshooting.md)。
- **`python scripts/zhihu.py relogin`**：Cookie 失效时用。

---

## 触发条件

- 提及：知乎、Zhihu、专栏、收藏夹、文章抓取、批量下载、Cookie、验证码、Obsidian、知识库同步、归纳、综述等
- 粘贴 **zhihu.com** / **zhuanlan.zhihu.com** 链接并希望获取正文、列表或问题页高赞综述
- 需要断点续传、图片落盘、反爬协助

---

## 工具与脚本路由

**优先** `python scripts/zhihu.py route <URL>`。受出厂/工作区上限约束。

| 用户丢的链接 | kind | 调用 |
|--------------|------|------|
| `/p/` 或 `zhuanlan.zhihu.com/p/{id}` | article | `zhihu.py fetch` |
| `/pin/{id}` 或 `/pins/{id}` | pin | `zhihu.py fetch` |
| `/question/{qid}/answer/{aid}` | answer | `zhihu.py fetch` |
| `/collection/{id}` | collection | `zhihu.py collection` |
| `/people/{slug}/collections` | collections | `zhihu.py collection`；`--collection 名称` 只爬一夹 |
| `/people/{slug}/columns` 或 `/column/{id}` | columns / column | `zhihu.py columns`；`--column 名称` 只爬一栏 |
| `/people/{slug}/posts` | posts | `zhihu.py posts --kind articles` |
| `/people/{slug}/answers` | answers | `zhihu.py posts --kind answers` |
| `/people/{slug}/pins` | pins | `zhihu.py posts --kind pins` |
| `/question/{id}`（无 `/answer/`） | question | `zhihu.py question`：默认高赞 TopN → JSON，再 `batch`；用户说「按推荐序」时加 `--sort recommend` |
| 裸 `/people/{slug}` | people | **跟读包**（专栏+文章+回答+想法，默认 `--since-last`） |

### 常见任务

| 任务 | 建议方式 |
|------|----------|
| 任意知乎链接 | `python scripts/zhihu.py route <URL>` |
| 收藏夹列表 | `collection`；`--collection 名称`、`--since-last` |
| 用户专栏 | `columns`；`--column 名称`、`--since-last` |
| 个人页文章 / 回答 / 想法 | `posts --kind articles\|answers\|pins\|both\|all` |
| 裸个人页跟读 | `route` 或 `follow` |
| 问题页回答 | `route` / `question`（默认高赞；「按推荐序」时 `--sort recommend`），再 `batch` |
| 点赞 / 收藏历史 | `history <URL或slug> <起始ISO> <输出.json> [--until …]` |
| 批量正文与图片 | `batch <列表.json>`；篇间隔 **delay ± jitter** |
| 写入 Obsidian 镜像 | `obsidian <文章目录> [Vault]` → `{Vault}/知乎收藏/` |
| 从镜像生成笔记 | `notes [Vault]` → `{Vault}/知乎笔记/` |
| 历史写入 Vault | `history-obsidian` |
| 失败清单 | `failures` |
| 登录 / 重登录 | `login` / `relogin` |
| 单篇 | `fetch`（文章/回答/想法） |
| 查看 / 固化上限 | `limits`；`--set key=value` 默认写工作区 |

命令示例按类型见 [references/workflows.md](references/workflows.md)。

---

## 主流程

1. 安装依赖：`scripts/requirements.txt` + Chromium。
2. **`python scripts/zhihu.py route <URL>`**。
3. **`python scripts/zhihu.py batch`** → `{workspace}/zhihu_articles_*/`。
4. （可选）**`obsidian`** → `{Vault}/知乎收藏/`。
5. （可选）**`notes`** → `{Vault}/知乎笔记/`。
6. 读 **`zhihu_run_summary.json`** 短收口，再按下面在对话里归纳。

中断后重跑同一条 `batch` 即可续跑。输出路径见 [references/paths.md](references/paths.md)；写库见 [references/obsidian.md](references/obsidian.md)。

### 抓完回复与归纳

归档流水线一次跑完。跑完后在**对话里**归纳。

**短收口：** 抓了几篇、写到哪、失败或需登录没有。

**归纳：** 先扫标题、赞数、开头，再按场景写进当次回复。

| 场景 | 对话里归纳 |
|------|------------|
| 问题页 | 共识、分歧、高赞里反复出现的点，并点出来自哪几条。深读赞数最高的 3～5 条，其余一句话带过 |
| 单篇 | 几条要点 |
| 跟读 / 只补新的 | 本轮目录，每篇一句话 |
| 收藏夹 | 本轮目录，每篇一句话简介 |
| 点赞 / 收藏动态 | 用户问起这段时间在看什么时，按主题归纳 |

---

## 参考文件

按当前任务只读需要的那一篇：

| 何时 | 读 |
|------|----|
| 历史 / 专栏 / 个人页 / 问题页的命令示例 | [references/workflows.md](references/workflows.md) |
| batch 输出路径、Markdown 格式、工作区文件 | [references/paths.md](references/paths.md) |
| 写入 Obsidian | [references/obsidian.md](references/obsidian.md) |
| 验证页、空正文、失败重试、Cookie 保活 | [references/troubleshooting.md](references/troubleshooting.md) |

---

## Agent 自用工作流检查清单

```
□ 依赖与 playwright chromium 可用；必要时提示设置 ZHIHU_WORKSPACE
□ 用户丢了链接：先 route；裸个人页默认跟读包；单栏目用 --posts / --answers / --pins / --columns / --collections / --history
□ 收藏夹 collection；专栏 / 文章 / 回答 / 想法 / 问题页走对应命令（问题页默认高赞，「按推荐序」才加 --sort recommend）；增量 --since-last；再 batch
□ 用户说「以后默认…」→ limits --set，写入工作区配置
□ 有 Cookie 就带上；专栏 403 优先登录
□ 回复前读 zhihu_run_summary.json 短收口；归纳在对话里做（问题页多答综述，跟读/整夹给本轮目录）
□ obsidian → 知乎收藏；notes → 知乎笔记
□ 验证页或空正文：Cookie / relogin。排障读 references/troubleshooting.md
□ 单篇用 fetch，避免不必要批量
```
