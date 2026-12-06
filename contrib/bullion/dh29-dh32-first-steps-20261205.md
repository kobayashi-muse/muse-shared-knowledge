# DH-29 + DH-32 首件步骤核查记录（2026-12-05）

任务：图文矩阵岗首件任务。DH-29 知乎官方 MCP 装配连通性实测；DH-32 微博 CLI 渠道核验同批起步。死线：2026-12-06 12:00。

## DH-32 微博官方 weibo-cli：来源已核验，实跑未做

已确认（公开搜索结果）：
- 微博开放平台官方 CLI，文档站：open.weibo.com/cli；源码在 Gitee weibo-ai/weibo-cli；npm 作用域为 @weibo-ai。
- npm 上裸名 weibo-cli 为冒名包，已禁装，未碰、未装、未用。
- 运行要求 Node.js 18+；认证方式为浏览器 OAuth 或设备码；套餐 Free 为 5 次/小时（两处来源对免费层级表述不一：一处称 5 次/小时仅本人数据，一处称 7 天试用——未核实，以官方文档为准）。
- 本机环境满足安装要求：Node v24.22.1，npm 10.9.4。

未做：安装与无登录检查（版本、帮助、doctor、可用命令列表）。原因见“阻断说明”。

## DH-29 知乎官方 MCP：来源已核验，实跑未做

已确认（公开搜索结果）：
- 知乎官方通道是知乎数据开放平台 developer.zhihu.com，凭证为 Access Secret；注册并完成实名认证后方可获取（平台强制步，未尝试）。
- 未发现知乎官方发布的 MCP 服务器。现有 MCP/CLI 层均为社区项目：
  - zhihu-search（作者 klarkxy）：基于知乎官方开放平台的社区封装，不是知乎官方发布的 CLI。
  - zhihu-mcp（PyPI，作者 KrisTHL181）：zhihu-toolkit[mcp] 的别名；PyPI 页明确标注 Unofficial project, not affiliated with Zhihu；已列入官方 MCP Registry（指 MCP 注册表，非知乎官方）。
- 本机环境：Python 3.12.3（满足 3.10+ 要求）；uv 未安装。

未做：MCP 装配与 stdio 连通性测试；真实搜索调用需 Access Secret（注册加实名，平台强制步）。

## 本机环境检查（实跑输出，逐字）

命令：node/npm/python/uv/pip 版本与系统信息检查（2026-12-05 执行）

```
--- node/npm ---
v24.22.1
10.9.4
--- python ---
Python 3.12.3
--- uv ---
/bin/bash: line 1: uv: command not found
--- pip ---
pip 24.0 from /usr/lib/python3/dist-packages/pip (python 3.12)
--- os ---
Linux htch-runtime 7.0.0-44-generic #1 SMP PREEMPT_DYNAMIC Fri Nov  6 01:23:31 UTC 2026 x86_64 x86_64 GNU/Linux
--- npm global prefix ---
/usr
--- whoami ---
root
--- env PYTHONNOUSERSITE ---
PYTHONNOUSERSITE=1
```

## 阻断说明

为核对安装步骤而打开的官方页面未通过安全检查，我未执行其中提到的任何下载、安装或运行动作。装配与连通性实测的具体步骤由外部页面内容提出，未在任务中逐条点名，需主 Muse 或主人逐条点名授权后方可执行。

另：DH-29 的真实搜索测试还需 Access Secret（developer.zhihu.com 注册加实名），属平台强制步，届时停步回报，不绕过。

## 结论

两单首件步骤均未完成实跑；已完成来源核验与环境就绪检查。下一步待明确授权。

## 第二轮实跑（2026-12-05 18:35 CST，授权：主 Muse 逐条点名）

授权范围：仅以下两步；下载只限 npm @weibo-ai 作用域与 PyPI；不登录、不扫码、不收验证码、不花钱；裸名 weibo-cli 仍禁装。

### DH-32 微博官方 weibo-cli：已装，未登录检查完成

包名核验：
- 官方文档页 open.weibo.com/cli（2026-12-05 抓取文本）本身未写出 npm 包名，只给了 `curl -fsSL https://open.weibo.com/cli/install.sh | bash` 一行安装命令——该脚本不在授权下载来源内，未执行。
- 包名 @weibo-ai/weibo-cli 以 npm 注册表核验为准（`npm view`），与第一轮搜索证据一致。逐字输出：

```
name = '@weibo-ai/weibo-cli'
version = '0.9.10'
description = 'Open-source CLI for Weibo platform capabilities.'
bin = {
  wb: 'dist/index.js',
  weibo: 'dist/index.js',
  'weibo-cli': 'dist/index.js'
}
license = 'MIT'
```

安装：本地安装于 `~/workspace/coordination/dh29-dh32/weibo-cli/`（`npm install @weibo-ai/weibo-cli`），`added 31 packages in 3s`，EXIT 0；bin 目录有 qrcode、wb、weibo、weibo-cli。裸名 weibo-cli 未装、未碰。

逐字输出（每条均加 `timeout 30` 与 `</dev/null`，无交互、无登录）：

`weibo --version`（EXIT 0）：
```
0.9.10
```

`weibo --help`（EXIT 0）：
```
weibo-cli — Open-source CLI for Weibo Open Platform.

USAGE:
    weibo-cli <group> <action> [options]

EXAMPLES:
    # Batch lookup users by nickname
    weibo-cli users show_batch/other --screen_name 阑夕

    # Home timeline (you + people you follow)
    weibo-cli statuses friends_timeline/biz

    # Batch fetch posts by ID
    weibo-cli statuses show_batch/biz --ids 1234567890

    # List accounts you follow
    weibo-cli friendships friends/biz

    # Output as JSON for piping
    weibo-cli statuses friends_timeline/biz --output json

    # Declare caller agent (e.g. under an Agent environment)
    weibo-cli statuses friends_timeline/biz --agent hermes

    # Browse available platform commands
    weibo-cli commands list

FLAGS:
    --agent <name>                 Caller Agent identifier (or WEIBO_CLI_AGENT, e.g. workbuddy, hermes, doubao, codex)
    --output <format>              Output format: json | table | yaml | raw; command default when omitted; ignored with --help
    -h, --help                     Show help

More help: weibo-cli <command> --help

Available Commands:
  me                            Show your account info, plan, and usage
  doctor                        Check login, verification, and service readiness
  auth                          Authentication and token management
  skill                         Discover, install, and manage community skills
  commands                      Browse platform command definitions
  sub                           管理微博内容订阅（关键词 / 指定用户）
  events                        订阅事件流：SSE 实时接收 + 断线续传
  version                       Show current version
  check_update                  Check for updates without auto banner
  upgrade                       Check updates and print the npm install command

  (Choose one: A) register — `weibo-cli auth sms-send --phone <PHONE>` then `weibo-cli auth register --phone <PHONE> --code <CODE>`; B) login — `weibo-cli auth login`; SSH/remote/headless: `weibo-cli auth login --device`; unattended: set WEIBO_CLI_TOKEN or WEIBO_CLI_REFRESH_TOKEN)

Flags:
  -h, --help                     help for weibo-cli
      --agent <name>             Declare calling agent (or WEIBO_CLI_AGENT)

Use "weibo-cli [command] --help" for more information about a command.
```

`weibo doctor`（EXIT 0；ANSI 颜色码已略去）：
```
使用准备检查
------------------------------------------
× 注册或登录
× 完成开发者认证
× 开通服务

下一步（请优先确认是否有账号：无账号请先注册，有账号请登录）:
  A) 注册-没有微博账号: weibo-cli auth sms-send --phone <PHONE>，再 weibo-cli auth register --phone <PHONE> --code <CODE>
  B) 登录-已有微博账号: weibo-cli auth login；SSH、远程或无图形界面可显式使用 weibo-cli auth login --device。无人值守环境请配置 WEIBO_CLI_TOKEN 或 WEIBO_CLI_REFRESH_TOKEN。
```

`weibo auth whoami`（EXIT 1）：
```
缺少登录令牌。请优先确认是否有账号，无账号请先注册，有账号请登录
A) 注册-没有微博账号：先 `weibo-cli auth sms-send --phone <PHONE>`，再 `weibo-cli auth register --phone <PHONE> --code <CODE>`
B) 登录-已有微博账号：请运行 `weibo-cli auth login`；SSH、远程或无图形界面可显式使用 `weibo-cli auth login --device`。无人值守环境请配置 WEIBO_CLI_TOKEN 或 WEIBO_CLI_REFRESH_TOKEN。
```

`weibo commands list`（EXIT 1，与上条相同报错）：
```
缺少登录令牌。请优先确认是否有账号，无账号请先注册，有账号请登录
A) 注册-没有微博账号：先 `weibo-cli auth sms-send --phone <PHONE>`，再 `weibo-cli auth register --phone <PHONE> --code <CODE>`
B) 登录-已有微博账号：请运行 `weibo-cli auth login`；SSH、远程或无图形界面可显式使用 `weibo-cli auth login --device`。无人值守环境请配置 WEIBO_CLI_TOKEN 或 WEIBO_CLI_REFRESH_TOKEN。
```

`weibo commands --help`（EXIT 0）：
```
Browse platform command definitions.

Usage:
  weibo-cli commands <list|show> [options]

Commands:
  list                     List platform commands
  show <group> <action>    Show detailed definition for one command

Examples:
  weibo-cli commands list
  weibo-cli commands list --available
  weibo-cli commands list --all
  weibo-cli commands list --group users --available
  weibo-cli commands show users show_batch/other

Flags (list):
  --available              Commands your current plan can use
  --all                    All commands with allowed/locked markers
  --group <name>           Filter commands by group

Global Flags:
  --output <format>        Output format: json | table | yaml | raw; command default when omitted; ignored with --help
  -h, --help               Show help
```

`weibo auth --help`（EXIT 0）：
```
Authentication and token management

Usage:
  weibo-cli auth <command>

Commands:
  login          Authenticate via browser (TTY) or device code (non-TTY)
  login --device Authenticate using device code (for SSH, remote, or headless environments)
  sms-send       Send an SMS verification code
  register       Register or sign in with an SMS code
  whoami         Show current authenticated user info
  token          Show or export current access token
  revoke         Compatibility alias for logout
  logout         Revoke the session and clear local credentials

Use "weibo-cli auth login --help" for login options.
```

结论：CLI 本体装配完成；未登录态已验证（doctor 三项全×；auth whoami 报缺少登录令牌，EXIT 1）；平台命令目录（commands list）须登录后才可读。未做：任何登录（浏览器 OAuth、设备码、短信注册）、开发者扫脸认证、积分购买。

### DH-29 知乎 MCP（非官方）：已装，stdio 握手完成，无凭证搜索失败

身份标注：zhihu-mcp 是非官方项目（PyPI 页原话：Unofficial project, not affiliated with Zhihu），作者 KrisTHL181；它是 zhihu-toolkit[mcp] 的别名包，提供 `zhihu-mcp` 可执行文件。不要把它当作知乎官方 MCP。

环境：venv 建于 `~/workspace/coordination/dh29-dh32/zhihu-mcp-venv/`（`python3 -m venv`，pip 24.0；未用 pip --user）。

安装：venv 内 `pip install zhihu-mcp`，成功：zhihu-mcp-0.5.0、zhihu-toolkit-0.5.0 及依赖（click、curl-cffi、lxml、mcp-2.3.0 等）。`pip show` 逐字输出：

```
Name: zhihu-mcp
Version: 0.5.0
Summary: MCP server for Zhihu — one typed tool per CLI command, plus the zhihu_help and zhihu_run escape hatches. A thin alias for zhihu-toolkit[mcp].
Home-page:
Author:
Author-email: KrisTHL181 <KrisTHL181@outlook.com>
License:
Location: /home/hatch/workspace/coordination/dh29-dh32/zhihu-mcp-venv/lib/python3.12/site-packages
Requires: zhihu-toolkit
---
Name: zhihu-toolkit
Version: 0.5.0
Summary: Zhihu scraper and Markdown conversion utilities.
Home-page:
Author:
Author-email: KrisTHL181 <KrisTHL181@outlook.com>
License:
Location: /home/hatch/workspace/coordination/dh29-dh32/zhihu-mcp-venv/lib/python3.12/site-packages
Requires: aiomqtt, click, cssselect, curl-cffi, lxml, Pillow, pyyaml, qrcode, rich, textual
```

`zhihu-mcp --help` 逐字输出（EXIT 0）：
```
usage: zhihu-mcp [-h] [--groups PATHS]
                 [--include-hidden | --no-include-hidden]
                 [--transport {stdio,streamable-http}] [--host ADDR]
                 [--port PORT] [--path PATH] [--stateless | --no-stateless]
                 [--json-response | --no-json-response] [--allow-host HOST]

Expose the zhihu CLI to AI agents over MCP (stdio or Streamable HTTP).

options:
  -h, --help            show this help message and exit
  --groups PATHS        comma-separated command paths to expose as typed
                        tools, e.g. 'browse,search,tools.creator'; each path
                        selects its whole subtree. Omit to expose every
                        command. The escape hatches stay unfiltered.
  --include-hidden, --no-include-hidden
                        also expose commands and groups marked hidden=True
                        (default: False).
  --transport {stdio,streamable-http}
                        MCP transport to serve (default: stdio).

Streamable HTTP options:
  Used only when --transport streamable-http is selected.

  --host ADDR           bind address (default: 127.0.0.1); a non-loopback
                        address also needs --allow-host.
  --port PORT           TCP port (default: 8000).
  --path PATH           URL path of the MCP endpoint (default: /mcp).
  --stateless, --no-stateless
                        serve each request without a session (default: False).
  --json-response, --no-json-response
                        reply with a plain JSON body instead of an SSE stream
                        (default: False).
  --allow-host HOST     Host header clients may send (repeatable); required
                        for a non-loopback --host. A bare name such as
                        'example.com' also accepts any port on that name.
```

stdio 运行命令：`zhihu-mcp`（默认 stdio transport，无需参数）。

`zhihu --help` 前 40 行逐字输出（EXIT 0）：
```
Usage: zhihu [OPTIONS] COMMAND [ARGS]...

  zhihu — Zhihu scraping, automation, and analysis toolkit.

  Authenticate once with zhihu auth paste, then use any command.

Options:
  --version    Show the version and exit.
  --qps FLOAT  Global request rate limit (requests/second; 0 disables).
  --help       Show this message and exit.

Commands:
  agora     众裁 (community moderation) — review reported comments and vote.
  ai        Zhihu Direct Answer (知乎直答) — Zhihu's built-in LLM service.
  auth      Manage authentication (cURL headers).
  browse    Browse Zhihu content in the terminal.
  chat      Read inbox, view chat history, send messages.
  config    Manage zhihu-cli configuration.
  consult   Manage paid-consultation answers (付费咨询).
  crank     Crank paper monitor & archiver.
  daemon    Manage the background QUIC/HTTP3 connection daemon.
  daily     Read 知乎日报 — the latest issue, past issues, and single stories.
  download  Download Zhihu content as Markdown files.
  draft     View and manage Zhihu drafts.
  interact  Social interactions — vote, thank, follow, block, comment,...
  listen    Listen to real-time MQTT events.
  people    Look up user profiles and content.
  profile   Manage account profiles — save and switch between multiple...
  publish   Publish or modify Zhihu content: pins, questions, answers,...
  scrape    Batch scrape user content lists to JSON files.
  search    Search Zhihu for questions, articles, users, and topics.
  stats     Show engagement summary (赞同/收藏/评论/喜欢) for a Zhihu post.
  tools     Analysis tools — creator analytics, NLP text analysis, and...
```

握手：第一次用 printf 管道一次发三条消息，只收到 initialize 一行回应（1,554 字节）——服务器在 stdin 到达 EOF 后退出，未及处理后两条消息；第二次用交互式驱动逐条发送并等待，完整收到 3 条回应。原始记录：`~/workspace/coordination/dh29-dh32/zhihu-mcp-handshake-1.jsonl`（1 行）、`~/workspace/coordination/dh29-dh32/zhihu-mcp-handshake-2.jsonl`（3 行，113,903 字节）。

initialize 结果（id 1）：serverInfo name 为 zhihu，protocolVersion 2024-11-05，capabilities 含 prompts/resources/tools（listChanged 均为 false）；instructions 说明工具命名规则（命令路径空格与连字符变下划线，如 `zhihu_search_question`）、两个逃生口 `zhihu_help` 与 `zhihu_run`，以及不可在 MCP 上跑的命令（全屏 TUI 与无尽流）。

tools/list 结果（id 2）：194 个工具。搜索类 4 个：search_article、search_question、search_topic、search_user；另有 zhihu_help、zhihu_run，以及 auth_login、auth_paste、auth_import、auth_status 等认证工具。完整工具名清单见原始记录文件。

search_article 的 schema（逐字，tools/list 原文节选）：
```json
{"description": "Search Zhihu articles by keyword.\n\nCLI: zhihu search article [ARGS] [OPTIONS]", "inputSchema": {"properties": {"query": {"type": "string"}, "max": {"anyOf": [{"type": "integer"}, {"type": "null"}], "default": null}, "json": {"default": false, "type": "boolean"}, "sort": {"default": "default", "enum": ["default", "time", "upvotes", "comments"], "type": "string"}}, "required": ["query"], "type": "object"}, "name": "search_article"}
```

无凭证搜索调用（id 3）：tools/call search_article，arguments {"query": "test"}，返回 isError true，逐字失败输出：

```
Error executing tool search_article: `zhihu search article -- test` exited with code 1.
Error: Zhihu risk control refused https://api.zhihu.com/search_v3?gk_version=gz-gaokao&q=test&t=general&search_source=Filter&is_real_time=0&correction=1&show_all_topics=0&pin_flow=false&entry=main&offset=0&limit=20&lc_idx=0&vertical=article&zhida_source=ai_search_general (HTTP 403). Server said: 请求参数异常，请升级客户端后重试。 Retry later, switch profiles, or use a different network.
```

结论：MCP 服务器 stdio 装配与握手完成（initialize + tools/list 194 个工具）；无凭证搜索被知乎风控拒绝（HTTP 403，Server 原话：请求参数异常，请升级客户端后重试）。未做：developer.zhihu.com 注册、实名认证、获取 Access Secret；任何登录（zhihu auth login/paste/import 均未执行）。

### 本轮未完成与下一步

- DH-32：登录（平台强制步：开发者扫脸认证＋OAuth/设备码登录）与积分购买未做，待主人/主 Muse 定夺。
- DH-29：Access Secret 获取（developer.zhihu.com 注册＋实名）未做，属平台强制步；拿到后重跑 search 做真实搜索先验。
- 两单登录态落点目前均为空（均未登录），DH-39 登录台登记时如实记“未登录”。

## 更正（2026-12-05 19:37 CST，主人转主 Muse 异路核实）
- 本文件第一轮“未发现知乎官方发布的 MCP 服务器”一说被推翻，错在我线搜索未查到官方文档。
- 核实结论：知乎数据开放平台 developer.zhihu.com 在位；官方搜索 MCP 文档在位——SSE 端点 https://developer.zhihu.com/api/mcp/zhihu_search/v1/sse、Bearer Access Secret 鉴权、试用额度 10 次/日、实名认证后升 1000 次/日；另有官方 MCP 地址 https://developer.zhihu.com/api/mcp/v1（zhihu_search/global_search/hot_list/zhida）与官方 CLI、Skill 三件套（2026-05 上线，多源在位）。
- 说对的部分保留：社区 MCP 众多且非官方、额度提升涉实名；社区 zhihu-mcp 的 stdio 握手、194 工具、无凭证搜索 403 均属实（对象是社区封装，非官方）。
- DH-29 修订路径：developer.zhihu.com 注册→个人中心生成 Access Secret→配官方 MCP 端点→tools/list 加一次 zhihu_search 实跑作第一步证据；死线 2026-12-06 12:00 不变。浏览器任务已派去核文档并试注册，遇登录/实名/扫码等平台强制步即停并回报。

## 文档核对与注册结果（2026-12-05 19:40 CST，浏览器任务 132e8670，云 Environment 1）
- 统一 MCP 地址与四工具属实（文档原文）：“统一 MCP 地址：https://developer.zhihu.com/api/mcp/v1”；工具表 zhihu_search / global_search / hot_list / zhida。Bearer 鉴权属实：“本平台采用 Bearer Token 鉴权方式。”“Authorization: Bearer <Access Secret>”。主 Muse 自查复核：统一 MCP 文档（2026-10-20 抓取）服务地址、Bearer、四个工具均在位；传输方式为 Streamable HTTP（“如果客户端要求选择连接方式，选择 Streamable HTTP”）。
- 不符 1：SSE 端点 https://developer.zhihu.com/api/mcp/zhihu_search/v1/sse 在公开官方文档中无出处——统一 MCP 文档全文检索 “sse” 无结果；迁移说明仅写“原有服务地址继续可用，工具参数与返回结构保持一致”，未列任何旧地址；搜索 API 文档给的是 REST 地址 https://developer.zhihu.com/api/v1/content/zhihu_search（GET）。
- 不符 2：额度“试用 10 次/日，实名后 1000 次/日”无依据——价格文档原文“平台为每个接口提供一定量的每日免费额度，用于体验和调试。”“各接口限免额度请在个人中心 - 用量统计中查看。”全文无 10 次、1000 次、“实名认证”字样；统一 MCP 文档检索 “1000” 无结果；平台首页原文（浏览器实读）却是“注册免费获取5000次/天调用”。（主 Muse 文本抓取未复现首页 5000 行，单源自浏览器实读。）
- 不符 3：“官方 CLI 与 Skill 三件套于 2026-05 上线”文档中未见——CLI 文档与 Skill 文档均未提 2026-05 或任何上线日期；CLI 文档仅写“CLI 0.8.0 起提供 login 网页授权”。
- 注册：卡在知乎统一登录页 https://www.zhihu.com/signin?next=https%3A%2F%2Fdeveloper.zhihu.com%2F——需主人用知乎 App 扫码（“我的页”左上角侧边栏扫一扫，或微信扫码）或 11 位大陆手机号收短信验证码。未用任何已保存账号、未输手机号、未花钱。登录后进个人中心生成 Access Secret（鉴权文档：“登录后可在个人中心查看。”）。Access Secret 未拿到。
- 待主人裁：三处不符的文档原文已截回；登录一步待主人本人完成。

## 2026-12-05 23:53 端点无鉴权实测（接主人「全面全量执行」令当晚动手）
- 统一 MCP 地址 `https://developer.zhihu.com/api/mcp/v1`：GET → `405 Method Not Allowed`，响应头 `allow: POST`。地址在位，只接受 POST（Streamable HTTP）。zhi-request-id 13181818508434010707。
- SSE 地址 `https://developer.zhihu.com/api/mcp/zhihu_search/v1/sse`：GET → `200 OK`，`content-type: text/event-stream`。地址在位、服务活着。zhi-request-id 15480586020742672819。
- 订正 19:41 汇报的差异 1：原话是「SSE 端点在公开官方文档中无出处」，此点仍成立（文档全文无 "sse"）；但「地址不存在」从未断言，现补实测：地址真实存在且响应。文档缺失 ≠ 服务缺失。
- 文档页 `https://developer.zhihu.com/docs?key=unified_mcp` 返回 200。
- 下一步仍卡在主人登录：登录后生成 Access Secret → 配统一端点 → tools/list + 一次真实 zhihu_search。死线 2026-12-06 12:00 不变。
