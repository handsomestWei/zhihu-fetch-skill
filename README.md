<div align="center">

<p>
  <img src="docs/readme-banner.jpg" alt="知乎抓取：从链接到可检索的笔记库" width="100%">
</p>

# 知乎抓取.skill

> 把知乎收藏、专栏、文章和回答，整理成带图片的 Markdown，并可写入个人知识库（Obsidian）。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Chromium-45ba4b.svg)](https://playwright.dev/)
[![AgentSkills](https://img.shields.io/badge/AgentSkills-Standard-green)](https://agentskills.io)

<br>

收藏夹里攒了一堆文章，想**归档成笔记**？<br>
希望**图片一起保存**、中断了还能**接着抓**？<br>
想收进**个人知识库（Obsidian）**，并按主题分好类？

在支持技能的 AI 助手里加载本仓库，丢一条知乎链接或直接说需求即可。命令与排障见 [`SKILL.md`](SKILL.md)。

[功能特性](#功能特性) · [运行效果](#运行效果) · [安装](#安装) · [使用](#使用)

</div>

---

## 和官方 CLI 的区别

> 官方能搜、能看热榜，给的多是摘要和链接。

知乎是高质量的中文内容平台。官方 CLI 仅能搜索、热榜、直答，以及读取你自己的部分数据。本技能覆盖更广：收藏夹、专栏、个人主页、问题页、想法、点赞与收藏动态，都能抓成带图的 Markdown，写入本地个人知识库，当作日后可检索、可复用的认知底稿，慢慢搭起自己的知识与认知体系。

## 功能特性

| 能力 | 使用场景 |
|------|----------|
| 收藏夹 | 夹子里攒了一堆好文，想整夹备份，或只抓某一夹、只补后来新藏的 |
| 专栏 | 喜欢某个专栏，想把里面的文章一次存齐 |
| 个人主页 | 想把某位作者的文章、回答、想法一起归档，有新的再补上 |
| 问题页 | 对某个问题感兴趣，想一次性拿到高赞 TopN 的回答，并看到共识和分歧；也可以改成推荐序 |
| 点赞 / 收藏动态 | 想回顾自己一段时间里点过赞、收藏过什么 |
| 正文与图片 | 不只要链接，还要把正文和配图存成本地笔记；失效的会跳过，中途断了也能接着抓 |
| 登录 | 扫一次码就能持续用，过期了再登一次就行 |
| 个人知识库（Obsidian） | 想把抓下来的内容收进自己的库：原文镜像进「知乎收藏」，按主题分好类 |

---

## 运行效果

<table width="100%" border="1" cellpadding="12" cellspacing="0">
<tr>
<th width="50%" align="center">批量抓取<br><sub>抓取进度与剩余篇数</sub></th>
<th width="50%" align="center">写入个人知识库（Obsidian）<br><sub>「知乎收藏」主题分类与关系图谱</sub></th>
</tr>
<tr>
<td width="50%" valign="top" align="center">
<img src="docs/openclaw-run.jpg" alt="Agent 对话：批量抓取进度" width="100%" />
</td>
<td width="50%" valign="top" align="center">
<img src="docs/obs.jpg" alt="Obsidian：知乎收藏分类与关系图谱" width="100%" />
</td>
</tr>
</table>

---

## 安装

把本仓库放到你所用 AI 助手约定的技能目录（Cursor、Claude Code、OpenClaw 等路径不同），重启或刷新技能列表，确认「知乎抓取」已出现即可。

首次使用时，助手会按 [`SKILL.md`](SKILL.md) 自行准备运行环境；若提示缺少依赖或需要登录，按对话说明操作。

---

## 使用

在对话里用自然语言说即可，例如：

- 「把这个收藏夹抓下来，写进我的 Obsidian」
- 「把这个作者的主页收进知识库，有新的再补上」
- 「这个问题要高赞前几条，并帮我归纳一下」
- 「把这个专栏一次性存齐」

也可以直接粘贴知乎链接：收藏夹、专栏、文章、回答、想法、问题页、个人主页，助手会按类型处理。

常见流程：先拿到列表 → 再抓正文和图片 → 可选写入个人知识库（Obsidian 的「知乎收藏」）。抓完后，助手会在对话里归纳本轮内容（问题页会带上高赞里的共识和分歧）。

---

<div align="center">

MIT License © [handsomestWei](https://github.com/handsomestWei/)

</div>
