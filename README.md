# Claude Code / Codex 配置与报错手册

Claude Code、Codex、Claude 桌面版、CC Switch、Cherry Studio 怎么配置第三方 API，配好后报错怎么排查，各软件最新版本号是多少——这个仓库把这些整理成可以直接照做的纯文字手册，每天自动更新各软件的最新版本号和更新说明摘要。

手册里的示例接入的是 xxapi（[https://xxapi.ai](https://xxapi.ai)）：注册后创建 API 密钥（API Key），把接入地址和密钥填进工具，就能调用 Claude、GPT 等模型，不需要登录 Anthropic 或 OpenAI 的官方账号，国内可直接访问，支付宝、微信充值。图文版新手教程在 [https://docs.xxapi.ai](https://docs.xxapi.ai)。

## 接入地址（先看这个）

| 工具 | 接口格式 | 接入地址 |
| --- | --- | --- |
| Claude Code、Claude 桌面版等 | Anthropic Messages | `https://xxapi.ai`（末尾不加 `/v1`） |
| Codex（命令行、桌面版）、Cherry Studio 等 OpenAI 兼容工具 | OpenAI 兼容 | `https://xxapi.ai/v1` |

一枚 API 密钥只属于一个分组，只能用这个分组里的模型：Claude 模型用 Claude Code 分组的密钥，GPT 模型用 Codex 分组的密钥，两个工具都用就各建一枚。模型 ID 以 [模型广场](https://xxapi.ai/pricing) 为准。

## 配置教程

| 篇目 | 适合谁 |
| --- | --- |
| [注册并创建 API 密钥](docs/01-register-and-api-key.md) | 第一次使用，先做这一步 |
| [Claude Code 配置第三方 API（安装、环境变量、settings.json）](docs/02-claude-code.md) | 在终端用 Claude Code 写代码 |
| [Codex CLI 配置第三方 API（config.toml）](docs/03-codex-cli.md) | 在终端用 Codex |
| [Codex 桌面版配置第三方 API](docs/04-codex-desktop.md) | 用 ChatGPT 桌面应用里的 Codex |
| [CC Switch 下载与配置（Claude Code / Codex 一键切换）](docs/05-cc-switch.md) | 不想手改配置文件，用图形界面切换 |
| [Claude 桌面版接入第三方 API](docs/06-claude-desktop.md) | 用 Claude Desktop 桌面窗口 |
| [Cherry Studio 接入 Claude、GPT](docs/07-cherry-studio.md) | 在聊天软件里用 Claude、GPT |
| [官方账号用不了？用 API 不需要官方账号](docs/08-no-official-account.md) | 想弄清 API 方式和官方账号的区别 |
| [GPT Image 2 API 调用示例（curl / Python）](docs/11-gpt-image-2-api.md) | 用代码生成图片 |

## 常见报错排查

完整手册：[Claude Code / Codex 常见报错排查](docs/09-errors.md)（23 种报错，每种写清现象、原因和照做步骤）。最常见的几种：

| 报错原文（节选） | 最常见的原因 | 怎么做 |
| --- | --- | --- |
| 返回一整页网页、404、`stream disconnected before completion` | 地址少了或多了 `/v1` | [看第 1 节](docs/09-errors.md#e01) |
| 当前分组 … 暂不支持模型 … | 密钥分组和模型对不上 | [看第 4 节](docs/09-errors.md#e04) |
| 余额不足、该密钥额度已用完 | 余额或密钥额度不够 | [看第 5 节](docs/09-errors.md#e05) |
| `ECONNREFUSED` | 桌面版连的是本机地址或旧代理 | [看第 8 节](docs/09-errors.md#e08) |
| `input_schema does not support oneOf, allOf, or anyOf` | Codex 经 CC Switch 转换调用 Claude 模型 | [看第 10 节](docs/09-errors.md#e10) |
| 压缩已中断、`Model … is not available in group …` | Codex 对话中途换了模型 | [看第 12 节](docs/09-errors.md#e12) |
| `401 … url: https://api.openai.com/v1/responses` | Codex 老对话还在连官方 | [看第 3 节](docs/09-errors.md#e03) |
| `CERTIFICATE_VERIFY_FAILED` | 电脑时间、代理或杀毒软件 | [看第 16 节](docs/09-errors.md#e16) |

## 各软件最新版本

<!-- versions:start -->
| 软件 | 最新正式版 | 发布日期（UTC） | 教程 |
| --- | --- | --- | --- |
| Claude Code | [2.1.358](https://github.com/anthropics/claude-code/releases/tag/v2.1.358) | 2026-12-24 | [安装与配置](docs/02-claude-code.md) |
| Codex CLI | [0.180.0](https://github.com/openai/codex/releases/tag/rust-v0.180.0) | 2026-12-23 | [安装与配置](docs/03-codex-cli.md) |
| CC Switch | [4.0.67](https://github.com/farion1231/cc-switch/releases/tag/v4.0.67) | 2026-12-31 | [下载与配置](docs/05-cc-switch.md) |
| Cherry Studio | [2.2.12](https://github.com/CherryHQ/cherry-studio/releases/tag/v2.2.12) | 2026-12-25 | [下载与配置](docs/07-cherry-studio.md) |

数据来自各软件官方 GitHub Releases 和 npm，每天自动检查，版本变化时更新（最近一次变化：2027-01-01）。更新说明摘要见 [docs/versions.md](docs/versions.md)。
<!-- versions:end -->

## 链接

- 官网与注册：[https://xxapi.ai](https://xxapi.ai)，注册页 [https://xxapi.ai/sign-up](https://xxapi.ai/sign-up)
- 图文版新手教程：[https://docs.xxapi.ai](https://docs.xxapi.ai)
- 模型广场：[https://xxapi.ai/pricing](https://xxapi.ai/pricing)
- 视频教程：[YouTube @xxapi-ai](https://www.youtube.com/@xxapi-ai)

## 许可

文章以 [CC BY 4.0](LICENSE) 发布，转载请保留出处 [https://xxapi.ai](https://xxapi.ai)。版本号和更新说明摘要来自各软件官方发布页，版权归原作者。Claude、Claude Code 是 Anthropic 的商标，ChatGPT、Codex、GPT 是 OpenAI 的商标，CC Switch、Cherry Studio 属于各自的开源项目；本仓库与这些公司和项目没有隶属关系。

联系：support@xxapi.ai
