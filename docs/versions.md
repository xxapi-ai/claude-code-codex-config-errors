# Claude Code、Codex、CC Switch、Cherry Studio 最新版本号与更新说明

这一页每天自动检查一次，数据来自各软件官方 GitHub Releases 和 npm registry，版本变化时才更新。更新说明摘要是官方原文的前几条，完整内容请点版本号看官方发布页。

最近一次版本变化：2026-12-29（北京时间）

## Claude Code 2.1.358

- 发布日期（UTC）：2026-12-24
- 官方发布页：https://github.com/anthropics/claude-code/releases/tag/v2.1.358
- npm：`@anthropic-ai/claude-code` latest 标签 2.1.358，stable 标签 2.1.352
- 教程：[Claude Code 安装与配置](02-claude-code.md)

更新说明摘要（官方原文节选）：

> - Windows: Improved auto mode to check an `rm` in Git Bash whose target isn't written out, such as `cd out && rm -rf *`, instead of asking or refusing

## Codex CLI 0.180.0

- 发布日期（UTC）：2026-12-23
- 官方发布页：https://github.com/openai/codex/releases/tag/rust-v0.180.0
- npm：`@openai/codex` latest 标签 0.180.0
- 教程：[Codex CLI 安装与配置](03-codex-cli.md)

更新说明摘要（官方原文节选）：

> - Set reasoning effort with `--effort` in `codex exec` and `codex review`. Local runs also support `--verbosity` and `--reasoning-summary`. (#68370, #68374, #683…
> - Control service tier, approval reviewer, web search, and memory reads directly from local `codex exec` commands. (#68914, #68935, #68944, #68947)
> - Eligible `workspace-write` sessions now default to automatic approval review, while respecting explicit reviewer choices and managed policies. (#68884)
> - Codex can follow long-running MCP tasks to completion and display live progress in the TUI and `codex exec`. (#68372, #68972)
> - Start a new session, resume a thread by name or ID, or open settings while a turn is running. (#68939)

## CC Switch 4.0.65

- 发布日期（UTC）：2026-12-29
- 官方发布页：https://github.com/farion1231/cc-switch/releases/tag/v4.0.65
- 教程：[CC Switch 下载与配置](05-cc-switch.md)

更新说明摘要（官方原文节选）：

> - Grok Build Desktop（原来的 Cursor）现在可以和 Grok Build CLI 一起管理：切换登录账号、同步第三方 API Key、MCP 和插件，也能统计它的用量。

## Cherry Studio 2.2.12

- 发布日期（UTC）：2026-12-25
- 官方发布页：https://github.com/CherryHQ/cherry-studio/releases/tag/v2.2.12
- 教程：[Cherry Studio 下载与配置](07-cherry-studio.md)

更新说明摘要（官方原文节选）：

> - [Local Models] Run GGUF chat models locally with hardware-aware recommendations and NPU detection, resumable parallel downloads with mirror speed probing, and …
> - [Models] Providers appear as independent rows in Model Services even when they share a preset; reorder each row or add another instance from its menu.
> - [Models] Added Gemini Helium to the Gemini provider and Hunyuan 4.1 Flash to the OpenRouter catalog.
> - [Chat] Added a "Show message header" setting; with headers hidden in bubble style the assistant name shows in the conversation top bar, and merged imported rep…
> - [Chat] Live process groups default to a compact header with a one-line latest-step preview, with a Message Settings option to expand every live step, and compl…

升级后怎么配置、遇到报错怎么办，见 [配置与报错手册首页](../README.md) 和 [常见报错排查](09-errors.md)。
