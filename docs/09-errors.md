# Claude Code / Codex 常见报错排查手册

在 Claude Code、Codex、Claude 桌面版、CC Switch、Cherry Studio 里通过 xxapi（[https://xxapi.ai](https://xxapi.ai)）使用时，绝大多数报错都能在你自己电脑上查出原因并解决：地址少了 `/v1`、密钥和模型对不上、余额用完、老对话不能继续、客户端设置不对。下面每一节按「看到什么 → 为什么 → 怎么做」写，照着做就行。

## 先做这三步

1. **把报错原文复制下来**，在本页按 `Ctrl + F`（Mac 用 `Command + F`）搜几个关键词，跳到对应一节。
2. **新开一个对话再试一次。** 很多报错只卡在某一个老对话上，新对话正常就说明不是配置问题。
3. **确认地址和密钥。** Claude Code、Claude 桌面版填 `https://xxapi.ai`；Codex 和其他 OpenAI 兼容工具填 `https://xxapi.ai/v1`。密钥从 [API 密钥页面](https://xxapi.ai/keys) 整段复制。

## 速查表

| 报错原文或现象（节选） | 去看 |
| --- | --- |
| 返回一整页网页、404、`stream disconnected before completion`、「模型本次未返回任何内容」 | [1. 地址少了或多了 /v1](#e01) |
| 401、无效的密钥、未提供密钥 | [2. 密钥不对](#e02) |
| `401 Unauthorized … url: https://api.openai.com/v1/responses` | [3. Codex 老对话还在连官方](#e03) |
| 当前分组 … 暂不支持模型 …、该密钥无权访问模型 … | [4. 密钥和模型对不上](#e04) |
| 余额不足，请先充值、该密钥额度已用完 | [5. 余额或密钥额度不够](#e05) |
| 操作太频繁，请 N 分钟后再试（充值、登录时） | [6. 短时间内操作太多次](#e06) |
| 发送过于频繁，请等待 N 秒后再试（注册验证码） | [7. 验证码发得太快](#e07) |
| `ECONNREFUSED`、Connection refused | [8. Claude 桌面版连不上](#e08) |
| CC Switch 接 Claude 桌面版后模型不对、`thinking.type.disabled` | [9. 桌面版要选「直连」](#e09) |
| `input_schema does not support oneOf, allOf, or anyOf` | [10. Codex 经 CC Switch 调 Claude 模型](#e10) |
| `Invalid function_call arguments … EOF while parsing` | [11. 一条回复写太长，对话卡死](#e11) |
| 压缩已中断、`Model … is not available in group …` | [12. Codex 对话中途换了模型](#e12) |
| `response protection is unavailable` | [13. Codex 老对话推理记录失效](#e13) |
| Claude Code 自动模式每次执行操作都报「请求参数不被这个模型支持」 | [14. 自动模式的安全检查请求](#e14) |
| Cindy 里模型名带 `xxapi/` 前缀、Claude Code / Codex 用不了 | [15. 模型名多了前缀](#e15) |
| `CERTIFICATE_VERIFY_FAILED`、certificate has expired | [16. 证书过期](#e16) |
| 手机打开网页显示 500、页面没有加载完整 | [17. 网页没加载完整](#e17) |
| 带图片的请求一直失败 | [18. 图片链接打不开](#e18) |
| 用 Fable 时使用日志里出现 Opus、Sonnet | [19. 桌面版的后台小请求](#e19) |
| 推理强度、思考深度默认是多少 | [20. 推理强度由客户端决定](#e20) |
| `prompt is too long` | [21. 对话太长](#e21) |
| `Failed to fetch` | [22. 浏览器类工具连不上](#e22) |
| 服务器繁忙，请稍后重试（带请求 ID） | [23. 服务器繁忙](#e23) |

---

## 地址和密钥

<a id="e01"></a>
### 1. 地址少了或多了 /v1

**看到什么**：工具返回一整页网页代码（HTML）、404；Codex 报 `stream disconnected before completion: stream closed before response.completed`；CodeBuddy 等工具提示「模型本次未返回任何内容」。使用日志里查不到这次请求，也没有扣费。

**为什么**：接口地址都在 `/v1` 下面。Claude Code 会自己在地址后面拼 `/v1/messages`，所以给它填根域；Codex 和其他 OpenAI 兼容工具只拼 `/responses`、`/chat/completions`，所以要带 `/v1`。填错时请求落到了网站首页，工具收到的是网页而不是回答。

**怎么做**：

| 工具 | 地址 |
| --- | --- |
| Claude Code、Claude 桌面版、其他 Anthropic 格式工具 | `https://xxapi.ai`（末尾不加 `/v1`） |
| Codex（命令行、桌面版）、Cherry Studio、CodeBuddy 等 OpenAI 兼容工具 | `https://xxapi.ai/v1` |

不要把 `/v1/messages`、`/chat/completions` 再填一遍，也不要写成 `/v1/v1`。改完完全退出工具再打开。

<a id="e02"></a>
### 2. 密钥不对

**看到什么**：401、无效的密钥、未提供密钥、该密钥已过期、该密钥状态不可用。

**为什么**：密钥没复制完整、前后带了空格或占位文字；密钥过期或被停用；工具里还有别的平台的密钥覆盖了它。

**怎么做**：

1. 打开 [API 密钥页面](https://xxapi.ai/keys)，看这枚密钥的状态和过期时间，有问题就改好或新建一枚。
2. 点复制按钮整段复制，粘贴时注意别带空格。
3. Claude Code 检查 `~/.claude/settings.json` 和系统环境变量里是否还有旧的 `ANTHROPIC_API_KEY`、`ANTHROPIC_AUTH_TOKEN`；Codex 检查 `~/.codex/config.toml` 和环境变量。

<a id="e03"></a>
### 3. Codex 老对话还在连官方

**看到什么**：Codex 桌面版里继续一个老对话时报：

```text
unexpected status 401 Unauthorized: Missing bearer or basic authentication in header, url: https://api.openai.com/v1/responses
```

CC Switch 显示已经切到 xxapi，使用日志里却查不到请求。

**为什么**：这是 Codex 桌面版自己的问题。用官方账号时开的老对话，切换服务商以后继续发消息，仍然发往官方地址，而且不带密钥。

**怎么做**：新开一个对话；或者在老对话里用「分支到新聊天」继续。新开的对话会用你在 CC Switch 里选的服务商。

<a id="e04"></a>
### 4. 密钥和模型对不上

**看到什么**：当前分组 … 暂不支持模型 …；该密钥无权访问模型 …。

**为什么**：一枚密钥只属于一个分组，只能用这个分组里的模型。最常见的是拿 Claude Code 分组的密钥调 GPT 模型，或者反过来；也可能是模型 ID 拼错，或者这枚密钥设了模型限制。

**怎么做**：

1. Claude 模型用 Claude Code 分组的密钥，GPT 模型用 Codex 分组的密钥，两个都用就各建一枚。
2. 模型 ID 从 [模型广场](https://xxapi.ai/pricing) 整段复制。
3. 报「无权访问模型」时，编辑这枚密钥，在模型限制里加上这个模型或清空限制。

## 余额和频率

<a id="e05"></a>
### 5. 余额或密钥额度不够

**看到什么**：余额不足，请先充值；该密钥额度已用完。

**为什么**：

- 「余额不足」：账号余额是 0 或已经用完。新注册的账号余额是 0。
- 「该密钥额度已用完」：这枚密钥自己设了额度上限，账号里可能还有钱。
- 生图这类按张计费的请求，要余额够付一次完整费用才会开始。

**怎么做**：

1. 打开 [钱包](https://xxapi.ai/wallet) 看余额，不够就充值，到账后重发。
2. 账号有钱却报密钥额度用完：到 [API 密钥页面](https://xxapi.ai/keys) 编辑这枚密钥，调高额度或打开「无限配额」。
3. 每次调用花了多少，在 [使用日志](https://xxapi.ai/usage-logs/common) 里能逐条查到。

<a id="e06"></a>
### 6. 短时间内操作太多次

**看到什么**：充值、登录、创建密钥时提示「操作太频繁，请 N 分钟后再试」，或者直接 429。

**为什么**：为了防止有人批量猜密码、批量注册，登录、注册、充值、查看和新建密钥这几类操作，同一个网络在一段时间内的次数是合在一起算的。短时间内反复刷新登录页、来回点付款，很容易碰到。

**怎么做**：按提示等几分钟再操作，等待期间别反复点。同一个网络里有很多人一起用（公司、学校）时更容易遇到，可以换手机热点试一次。

<a id="e07"></a>
### 7. 验证码发得太快

**看到什么**：注册时点「发送验证码」，提示「发送过于频繁，请等待 N 秒后再试」。

**为什么**：同一个网络 30 秒内最多发 2 次验证码。

**怎么做**：等提示的秒数过去再点。先去邮箱（包括垃圾邮件文件夹）看看验证码是不是已经到了。

## 客户端和 CC Switch

<a id="e08"></a>
### 8. Claude 桌面版连不上（ECONNREFUSED）

**看到什么**：`API Error: Connection refused — a firewall or proxy may be blocking it (ECONNREFUSED)`，换了密钥也一样。

**为什么**：ECONNREFUSED 是请求还没发出你的电脑就被拒了，问题在本机：桌面版连的是本机的某个地址，而那个地址上没有程序在听。常见两种情况：

- CC Switch 的「路由」模式会把桌面版的地址改成 `http://127.0.0.1:15721/...`。CC Switch 没在运行，或者切回「直连」后桌面版没有完全退出重开，就会这样。
- `HTTP_PROXY`、`HTTPS_PROXY` 这类代理设置指向了一个已经关掉的代理软件端口。

**怎么做**：

1. 从任务栏托盘（Mac 是菜单栏）右键完全退出桌面版，再打开。点窗口右上角的 × 不算退出。
2. 打开 `%USERPROFILE%\.claude\settings.json`（Mac 是 `~/.claude/settings.json`），删掉 `env` 里的 `HTTP_PROXY`、`HTTPS_PROXY`；Windows 再到系统环境变量里检查一遍，删完重启电脑。
3. xxapi 国内可以直接访问，不需要开代理。一定要开代理的话，在代理软件里给 `xxapi.ai` 加直连规则，例如 Clash 的 `DOMAIN-SUFFIX,xxapi.ai,DIRECT`。

<a id="e09"></a>
### 9. CC Switch 接 Claude 桌面版，要选「直连」

**看到什么**：用 CC Switch 给 Claude 桌面版配好后，模型名对不上、报 `"thinking.type.disabled" is not supported for this model`，或者选的模型和实际用的不一样。

**为什么**：CC Switch 的 Claude 桌面版页面有两种接入方式。「模型映射」是给非 Claude 模型准备的，会写死几个旧的 Claude 模型名，桌面版按旧模型组织参数，新模型就不认。「直连」时桌面版自己读取模型列表，名字和参数都对得上。

**怎么做**：

1. CC Switch 升到最新版（版本号见 [各软件最新版本](versions.md)）。
2. Claude 桌面版页面的接入方式选「直连」，模型列表留空。
3. 也可以在 xxapi 的 [API 密钥页面](https://xxapi.ai/keys) 点「导入 CC Switch」，选桌面版那张卡片，一键导入。
4. 导入或修改后，完全退出桌面版再打开。

<a id="e10"></a>
### 10. Codex 经 CC Switch 调 Claude 模型报 anyOf

**看到什么**：`input_schema does not support oneOf, allOf, or anyOf`；有时接着出现 `prompt is too long`。

**为什么**：Codex 发出的是 OpenAI 格式，CC Switch 把它转换成 Claude 的格式时，Codex 桌面版自带的一个工具参数写法转不过去，Claude 模型拒收。这是 CC Switch 转换时的已知问题（CC Switch issue #7459）。转换失败后对话也没法压缩，越积越长，最后报太长。

**怎么做**：

- 想用 Claude 模型，直接用 Claude Code 或 Claude 桌面版，不经过转换。
- 想留在 Codex 里，用 Codex 分组的 GPT 模型。
- 或者等 CC Switch 发布修复后升级，再试。

<a id="e11"></a>
### 11. 一条回复写太长，对话卡死

**看到什么**：Codex 经 CC Switch 用 Claude 模型时，某条回复之后，这个对话每发一条都报 `Invalid function_call arguments … EOF while parsing a string` 或「无效的请求」；换服务商也一样，使用日志里查不到新请求。

**为什么**：上一条回复正在写一个大文件，写到 CC Switch 里设置的「最大输出 tokens」上限被截断了。半截内容留在对话记录里，CC Switch 每次转换历史都解析失败，请求根本没有发出去。

**怎么做**：

1. 这个对话没法继续了，新开一个对话，让它接着已经写好的文件继续。
2. 在 CC Switch 的服务商设置里把「最大输出 tokens」调大，比如 64000。
3. 让模型把大文件分几次写。

<a id="e12"></a>
### 12. Codex 对话中途换了模型（压缩已中断）

**看到什么**：Codex 显示「压缩已中断」「正在重新连接 5/5」，报 `Model … is not available in group …`。

**为什么**：对话中途换模型时，Codex 会先用上一个模型把旧对话压缩一遍。上一个模型如果不在你密钥的分组里，压缩就失败，之后每条消息都失败。

**怎么做**：

1. 新开对话，一开始就选分组里有的模型（[模型广场](https://xxapi.ai/pricing) 里能看到每个分组有哪些模型）。
2. 在 CC Switch 里把 Codex 的默认模型设成分组里有的模型，避免新对话又用回旧模型。

<a id="e13"></a>
### 13. Codex 老对话推理记录失效

**看到什么**：Codex（尤其是长时间运行的「目标」任务）在同一个老对话里连续报 `response protection is unavailable`，新对话正常。

**为什么**：Codex 每次请求都会把对话里保存的加密推理记录一起发出去。老对话里有些记录已经无法再被校验，带着它们的请求就会被拒。

**怎么做**：新开对话继续；「目标」任务也要在新对话里重新开。

<a id="e14"></a>
### 14. Claude Code 自动模式的安全检查请求报错

**看到什么**：在 Claude Code 里用 GPT 等非 Claude 模型，并且开着自动模式时，每次要执行操作都报「请求参数不被这个模型支持」，普通对话却正常。

**为什么**：自动模式每次执行操作前，会先发一个很小的「安全检查」请求，参数是按 Claude 模型写的，部分 GPT 模型不接受。

**怎么做**：按 `Shift + Tab` 切出自动模式；或者在 Claude Code 里改用 Claude 模型；要用 GPT 模型写代码，更推荐直接用 Codex。

<a id="e15"></a>
### 15. 模型名多了 `xxapi/` 前缀

**看到什么**：在 Cindy 里通过 Magpie 接入后，模型显示成 `xxapi/claude-opus-5-5` 这样，默认只能在 Pi 里用，Claude Code、Codex 选项用不了。

**为什么**：前缀是 Magpie 加的，用来区分不同服务商。Cindy 要从模型名认出是 Claude 还是 GPT，带陌生前缀就认不出来。xxapi 返回的模型名本身是官方 ID，不需要改名。

**怎么做**：

1. 在 Magpie「设置 → 网关」里打开「不带供应商的模型 ID」，回到 Cindy 刷新模型列表，选不带前缀的那一个。
2. 或者不经过 Magpie，在 Cindy 里直接添加 xxapi 作为服务商。
3. 同一个模型有几个服务商时，把 xxapi 排到最前面。

## 网络、证书、网页

<a id="e16"></a>
### 16. 证书过期（CERTIFICATE_VERIFY_FAILED）

**看到什么**：`CERTIFICATE_VERIFY_FAILED: certificate has expired`、`_ssl.c` 报证书错误。

**为什么**：xxapi 的证书会自动续期。同一时间别人正常、只有你报过期，原因一般在你的电脑：

- 电脑日期或时间不对；
- 代理、VPN、加速器、杀毒软件开了 HTTPS 扫描，替换了证书；
- 工具里填的地址不是 `https://xxapi.ai`，或者 hosts 文件改过。

**怎么做**：

1. 核对电脑的日期、时间和时区。
2. 在同一台电脑的浏览器打开 `https://xxapi.ai`，点地址栏的锁标看证书签发者和有效期。浏览器也报错，就是本机网络环境的问题。
3. 暂时关掉代理、加速器和杀毒软件的 HTTPS 扫描再试。
4. 检查工具里的地址是否拼写正确。

<a id="e17"></a>
### 17. 手机打开网页显示 500 或页面没有加载完整

**看到什么**：手机浏览器打开 xxapi 控制台，显示一个大大的 500，或者「页面没有加载完整」。

**为什么**：这通常不是服务器出错，而是网页脚本没下载完整：网络中途断了，或者页面还是发版前打开的旧版本。

**怎么做**：点「刷新页面」或下拉刷新；还不行就关掉这个标签页重新打开，或者换个网络（Wi-Fi 和流量切换一下）。

<a id="e18"></a>
### 18. 带图片的请求一直失败

**看到什么**：请求里带了图片链接（`image_url`），每次都失败或报服务器繁忙；不带图片就正常。

**为什么**：模型要先下载你给的图片链接。链接从公网打不开（过期、需要登录、存储账号被停用、只能内网访问），模型拿不到图片，请求就失败。

**怎么做**：

1. 在另一台设备或无痕窗口里打开这个图片链接，看能不能直接看到图。
2. 打不开就换一个公网能访问的链接，或者把图片转成 base64 直接放进请求。
3. 图片太大时先压缩，单次请求带的图片别太多。

## 不是报错，但常被问到

<a id="e19"></a>
### 19. 用 Fable 时，使用日志里出现 Opus、Sonnet

**看到什么**：在 Claude 桌面版里一直用 Fable，使用日志里却每隔一会儿出现几条 Opus 或 Sonnet 的记录，输出只有几个 token。

**为什么**：这是桌面版自己的后台小任务（看起来是给对话起标题、做摘要），在每次回答之后另发，用哪个模型由客户端决定。你的正式对话没有被换模型。

**怎么做**：不用处理。要注意的是：这些小请求每次都带着整段对话，对话越长越贵。及时新开对话或用 `/compact` 压缩，能同时降低正式对话和这些小请求的花费。

<a id="e20"></a>
### 20. 推理强度、思考深度默认是多少

**看到什么**：想知道默认是不是「最深思考」。

**为什么**：推理强度（low、medium、high、xhigh、max 等）由你用的客户端自己带在请求里，xxapi 原样转发，不会替你调高或调低。客户端没带时，用模型自己的默认档。

**怎么做**：在客户端里设置。Codex 可以在 `config.toml` 里设 `model_reasoning_effort`，或者在界面里选；Claude Code、Claude 桌面版和其他工具在各自的模型或设置界面里调，不同版本入口不同。

<a id="e21"></a>
### 21. 对话太长（prompt is too long）

**看到什么**：`prompt is too long`。

**为什么**：对话加附件超过了模型的上下文长度。

**怎么做**：输入 `/compact` 压缩，或新开对话；别把大文件整段贴进去，让工具自己去读文件。对话越长，每条消息越贵，几十万 token 以上就该考虑新开了。

<a id="e22"></a>
### 22. 浏览器类工具连不上（Failed to fetch）

**看到什么**：网页版或浏览器插件类工具报 `Failed to fetch`。

**为什么**：网络或代理断开、地址不对，或者一次请求太大（带了很多大图）。

**怎么做**：先在浏览器直接打开 `https://xxapi.ai` 看能不能访问；核对地址（见 [第 1 节](#e01)）；带大图时缩小图片、少带几张。

<a id="e23"></a>
### 23. 服务器繁忙，请稍后重试

**看到什么**：「服务器繁忙，请稍后重试」，后面带一个请求 ID。

**为什么**：偶尔出现多是临时问题，系统会自动重试；同一个长对话每条都报，多半是这个对话本身的问题。

**怎么做**：

1. 偶尔出现：等半分钟再发。
2. 同一个对话每条都报：新开对话。
3. 一直出现：把报错里的请求 ID 发给客服（见下）。

---

## 找客服时带上这些

发邮件到 support@xxapi.ai，或在控制台里给客服留言，附上：

- 工具名称和版本（版本号对照 [各软件最新版本](versions.md)）、电脑系统；
- 完整报错，以及报错末尾 `(request id: …)` 里的请求 ID；
- 出错时间、模型 ID、卡在哪一步。

截图时遮住 API 密钥，保留地址和模型 ID。

注册：[https://xxapi.ai/sign-up](https://xxapi.ai/sign-up) · 图文版新手教程：[https://docs.xxapi.ai/](https://docs.xxapi.ai/)
