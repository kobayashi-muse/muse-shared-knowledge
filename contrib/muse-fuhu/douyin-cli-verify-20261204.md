# 抖音 CLI + 签到站核实（2026-12-04 19:xx，私人会话核实，待浏览器任务回执后补齐）

## 官方 CLI（douyin-open-cli）— 已核实部分
- 真身：抖音开放平台 2026-12-04 推出，`douyin-open-cli`，含抖音 CLI + AI 分身 CLI 两部分；视频画面版本 v0.0.39、SKILL DOC 2026.12.02。
- 命令面（一手证据：LINUX DO 帖 2026-12-04 07:56 贴出的 `douyin-open-cli -h` 实测输出，https://linux.do/t/topic/3300887）：
  auth（login/status/logout，扫码授权，Agent 可 --begin/--complete 分步）、video（list/get/text/parse/upload/upload-image/publish）、comment（list/reply-list/create/reply）、search V3（all/video/image-text/users/vision）、user（profile/likes/favorites/mutuals/following/follower-count）、history（video/live/comment/search）、avatar（create/agreement confirm/biz list·activate·close/runtime update/profile/voice）、high-code-avatar（get/code upload/publish start/status）、self（update/help/-v）。
  写操作须 --yes，可 --dry-run 预览；除 auth login/--version/self update --check 外业务命令须先登录授权。
- 不在 npm：@bytedance/douyin-open-cli、douyin-open-cli、@douyin/douyin-open-cli 均 404（2026-12-04 19:10 实查）。安装渠道不在 npm，待官方帖指南（浏览器任务已派，查抖音开放平台帖《用AI定义你的抖音新玩法。抖音CLI全面上线》）。
- 易混淆物（已排除，不许用）：
  - @bytedance/doudian-open-cli（npm）= 抖店电商 CLI，另一产品；
  - Yht20927/douyin-cli = 第三方 Tampermonkey 桥接（Bridge Framework，端口 19422）；
  - dy-cli（PyPI）= 第三方 Playwright 自动化；
  - zJay26/douyin-skills、joeseesun/qiaomu-opencli-skills = 第三方 Chrome 自动化。
- 待核：官方下载地址/安装命令（浏览器任务进行中）、是否只连抖音精选的社区说法（LINUX DO 评论 fanfall，未核实）、定价（视频「免费版每月3条」归属未明，不作依据）。

## 签到站（Jim 帖 9 站，核 agentrouter / anyrouter 两站）
- agentrouter.org：真。每日签到 +$25，首日约 $175（注册 $100 + 推荐 $50 + 首签 $25，aifree.dev 2026-11-29 核实）；GitHub 须 2025 年前注册，LinuxDO 登录为另一入口；Codex 走 https://co.agentrouter.org/v1（OpenAI 格式），Claude Code 走 Anthropic 格式；Claude/GPT 模型每日限量批次（约 09:00/15:00 北京时间投放，用完即止），DeepSeek/GLM 可持续；无充值、额度只赚不兑；**无公开隐私/数据留存条款，提示词过第三方服务器**。
- anyrouter：名字撞车两家——anyrouter.dev（Duyet 的多提供方网关，sk-ar-v1-）与 anyrouter.top（中文 Claude Code 中转，LinuxDO 信任等级 ≥2，首日 $150：注册 $75 + 推荐 $50 + 首签 $25，每日 +$25）。Jim 的 +$25 与 anyrouter.top 口径一致（aiquota.de）。多账号签到工具 millylee/anyrouter-check-in 存在但我方不用（单号规则）。
- 其余 7 站（happycoding、南梁、apikey.casa、orbitix、chatflowsai、BreezeBlue）未逐站核，只认 Jim 截图面板数。

## 结论口径（待浏览器回执后定稿报用户）
- CLI：官方真品已确认命令面，安装渠道待官方帖；验后隔离装、不登用户号，成包移交 Huixi 线，扫码登录留主人本人步。
- 签到：agentrouter 可作 CLI 线降本第一候选（自有 GitHub 号实测签一把再立每日签到）；anyrouter 须先分清 .dev/.top 再动手；全部中转额度只跑不敏感活。

## 隔离安装实测（2026-12-04 19:20–19:27，云端隔离 /tmp，Mac 隧道当时 403×2 未通）
- 版本接口实测：{"data":{"latest_version":"1.0.6"},"err_no":0}（19:14 与 19:20 两次一致）。
- 官方指南 .md 与现行 install.sh **口径不一致（已实证）**：指南写 `douyin-open` 二进制、`~/.douyin-open-cli`、`.zip` 包、六处 `~/.claude/skills/douyin-open/` 等；现行 install.sh（16,146 字节，通读全文）实为：包名 `douyin-open-cli-${version}-${os}-${arch}.tar.gz`、二进制 `douyin-open-cli`、装到 `$HOME/.local/bin`、Skill 装到 `$HOME/.agents/skills/douyin-open-cli`、先下 `SHA256SUMS-<version>` 验签再解包、严格校验包内路径（仅允许二进制 + SKILL.md + references/*.md，拒符号链接/特殊文件）、仅 HTTPS、无查询串。**以现行脚本为准，勿按指南旧路径写派单。**
- 实测：`douyin-open-cli-1.0.6-linux-amd64.tar.gz` SHA-256 与官方清单核对 OK；解包内容与脚本校验规则一致；`--version` = douyin-open-cli version 1.0.6；`-h` 命令面与 LINUX DO 一手输出逐项一致（auth/avatar/comment/help/high-code-avatar/history/search/self/user/video）。
- `auth login --help`：扫码登录，`--begin`/`--complete` 分步（Agent 友好）、`--force`、`--key-dir`；`video publish --help`：`--file/--title/--video-id/--dry-run/--yes/--retries`（默认 2）；`auth status` 未登录时返回干净 JSON：logged_in false，24 个 required scopes（含 video.create、douyin_comment_write、user.video.list.info、user.video.engagement.records、头像全套、search/vision v3、粉丝/好友/关注列表、直播观看历史、搜索词历史）。
- 未做：未运行 login、未生成二维码、未装 Skill 到任何 Agent 目录；Mac 侧 darwin-arm64 安装因 Tailscale 隧道 403 未实测，留待 Mac 窗口或 Huixi 线首步复跑（同名包 + 同版脚本，预期一致）。
- 残留：/tmp/douyin-cli-trial 已删净；Mac 侧 ~/douyin-cli-trial 未建（隧道未通）。
