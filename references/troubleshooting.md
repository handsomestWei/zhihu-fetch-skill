# 故障排查

出现验证页、空正文、403、中断或失败重试时读本文。

## 已知问题与对策

| # | 现象 / 原因 | 处理 |
|---|-------------|------|
| 1 | **Cookie 失效**：标题「安全验证」、`/account/unhuman` | 脚本内置 3 次重试（激进保活：访问文章页+模拟阅读）；仍失败则 **`python scripts/zhihu.py relogin`** |
| 2 | **收藏夹 API 分页**：带 `include` 时列表可能被截断 | **`zhihu.py collection`** 已内置 API ↔ DOM 切换；必要时减少 `include` 或走浏览器分页 |
| 3 | **反爬**：Headless 被识别 | Stealth、UA、间隔；必要时 **`zhihu.py interactive`** |
| 4 | **API 正文不完整**：`include` 只给摘要 | 批量与单篇流程中已优先 **页面 DOM** 拉全文 |
| 5 | **图片下载失败 / 404** | 失效图自动跳过，正文写「图片已失效」；网络/403 仍可保留原 URL |
| 6 | **Windows 控制台 GBK** | 脚本已 **`sys.stdout.reconfigure(encoding='utf-8')`** |
| 7 | **批量中断** | 再次运行 **`python scripts/zhihu.py batch`**，依赖 **`_progress.json`** |
| 8 | **失败项累积** | 散发失败记入 `_progress.json`；连续失败 ≥5 次中断并丢弃缓存；**`--retry-failed`** 可重试 |
| 9 | **原文 404（已删除/失效）** | `batch` 记为 `http_404` 并继续，不计入连续失败、不自动重试。篇间隔默认 **1.5±0.7 秒** |

## Cookie 保活

1. **主动 TTL 检测**（每篇文章）：`z_c0` 剩余 < 30 分钟时触发激进刷新
2. **常规保活**（每 5-8 篇）：访问知乎列表页 + 模拟滚动
3. **激进保活**（每 ~20 篇）：访问文章页 + 模拟阅读（停留 2-5 秒 + 滚动）
4. **被动检测**：是否被重定向到 `/account/unhuman` 或 `/signin`
5. **自动恢复**：失效时尝试 3 次激进保活
6. **Cookie 备份**：保活后写回文件（含 expires）
7. **安全退出**：结束前保存最新 Cookie + 当前进度

登录：`python scripts/zhihu.py login` 等到 **`z_c0`** 即可。可选校验页：环境变量 **`ZHIHU_VERIFY_URL`**，或 `python scripts/zhihu.py login "https://www.zhihu.com/..."`。Cookie 失效用 **`relogin`**。

## 失败处理

| 场景 | 行为 |
|------|------|
| 散发失败（中间有成功） | 记入 `_progress.json` 的 `failed`，后续跳过 |
| 连续失败 ≥ 5 次 | 中断抓取，丢弃缓存的失败记录，下次仍可重试 |

失败先缓存在内存；下一条成功时再写入进度文件。阈值：`CONSECUTIVE_FAIL_THRESHOLD = 5`。

```bash
python scripts/zhihu.py batch <列表文件> [输出目录] [图片目录] --retry-failed
```

## 排查顺序

```
正文全空？
  → Cookie（含 z_c0）→ 是否跳转验证页 → python scripts/zhihu.py relogin

图片失败？
  → 失效图会自动跳过；其它情况查网络/Referer/Cookie

批量中途停止？
  → 确认 _progress.json → 原命令重跑
```
