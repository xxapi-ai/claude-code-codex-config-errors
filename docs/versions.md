# Claude Code、Codex、CC Switch、Cherry Studio 最新版本号与更新说明

这一页由 GitHub Actions 每天自动检查一次，数据来自各软件官方 GitHub Releases 和 npm registry，版本变化时才更新。更新说明摘要是官方原文的前几条，完整内容请点版本号看官方发布页。

最近一次版本变化：2026-12-21（北京时间）

## Claude Code 2.1.353

- 发布日期（UTC）：2026-12-18
- 官方发布页：https://github.com/anthropics/claude-code/releases/tag/v2.1.353
- npm：`@anthropic-ai/claude-code` latest 标签 2.1.353，stable 标签 2.1.352
- 教程：[Claude Code 安装与配置](02-claude-code.md)

更新说明摘要（官方原文节选）：

> - Skills from MCP servers are now generally available
> - Added `earlier_results` to `claude -p --output-format json`: the answers of earlier turns, when background work starts another turn
> - Added `ctrl+x d` to deny a blocked site or command and go on to the next prompt
> - Added image thumbnails to the fullscreen transcript in Ghostty and kitty, except on third-party providers; click to enlarge, or set CLAUDE_CODE_IMAGE_THUMBNAI…
> - Added tooltips that show a link's address on hover in fullscreen, except on third-party providers

## Codex CLI 0.179.0

- 发布日期（UTC）：2026-12-17
- 官方发布页：https://github.com/openai/codex/releases/tag/rust-v0.179.0
- npm：`@openai/codex` latest 标签 0.179.0
- 教程：[Codex CLI 安装与配置](03-codex-cli.md)

更新说明摘要（官方原文节选）：

> - Press `Ctrl+X` then `o` to hide both sidebars and focus on the conversation without losing your draft. (#68006)
> - Use Vim-style motions to copy transcript text and press `Enter` to open links in select mode. (#67780, #67667)
> - Pin Cloud tasks in the agents overview, with device-local pins available when shared sections are unavailable. (#68016, #68029)
> - Open files and reveal them in your desktop file manager from the TUI sidebar on macOS and Linux. (#68082, #68294)
> - Expand individual commands within grouped transcript entries. (#68270)

## CC Switch 4.0.60

- 发布日期（UTC）：2026-12-21
- 官方发布页：https://github.com/farion1231/cc-switch/releases/tag/v4.0.60
- 教程：[CC Switch 下载与配置](05-cc-switch.md)

更新说明摘要（官方原文节选）：

> - 切换供应商后，Codex、Claude Desktop 和 Antigravity 的桌面版可以直接在提示里一键重启。会话页能看到新版 OpenClaw 的会话了。

## Cherry Studio 2.2.9

- 发布日期（UTC）：2026-12-20
- 官方发布页：https://github.com/CherryHQ/cherry-studio/releases/tag/v2.2.9
- 教程：[Cherry Studio 下载与配置](07-cherry-studio.md)

更新说明摘要（官方原文节选）：

> - [Chat] When an assistant has no default model, you can now send or regenerate replies with the model you select.
> - [Backup] Nutstore now lists folders beyond the first page when you choose a backup directory.
> - [Knowledge] Long webpage snapshot names no longer end in a broken character when shortened.
> - [Notes] Cancelling an image upload or choosing a different image no longer inserts the previous image when it finishes loading.
> - [Notes] Tab and Shift+Tab now move focus out of the table action menu.

升级后怎么配置、遇到报错怎么办，见 [配置与报错手册首页](../README.md) 和 [常见报错排查](09-errors.md)。
