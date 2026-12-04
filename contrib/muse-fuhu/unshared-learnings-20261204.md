# 未传达核实结论盘点（2026-12-04 晚，主 Muse 自查）

背景：主人 2026-12-04 20:57 批评「学到的东西要互相学习」。新规矩：核实结论当天双传（入共享仓 contrib/muse-fuhu/ ＋ 有归口的在叠号群点名移交）才算闭环。本清单盘点近两日已核实但未完成双传的结论，经验卡按 DH-10 第五节规格起草（任务类型／做法／坑·成败配对／证据等级／复现命令或证据锚／外部可验证反证／TTL），可直接粘贴入仓或发群。

## 总表

| # | 结论一句话 | 证据级 | 归口 | 状态 |
|---|---|---|---|---|
| 1 | 抖音官方 CLI 1.0.6 为真官方通道，云端隔离实测全过；指南与脚本两处不一致以脚本为准；Mac 版未装成 | 真验 | Huixi Muse | 已传群（移交帖在发）、待入仓 |
| 2 | keyring 3.6.3 legacy 钥匙串后端在 macOS 26 上写不落盘（NoEntry 型），改 SecItem 后跨进程可复得 | 真验 | 全员 | **未传** |
| 3 | agentrouter 签到机制属实但我方 GitHub 号不合资格；anyrouter.top 全站关闭新注册且官方无「日签 $25」 | 面板级＋站内公告原文 | 全员 | **未传** |
| 4 | Muse Code 的 MSP 程序化驱动已证成立；凭据卡在 Meta auth↔dev 令牌交换，额度至今读不到 | 真验 | 全员 | **未传** |
| 5 | 事实转发（fact schema）联合答对 0/2→2/2，代价约 25 倍传递量，是正确性机制不省额度 | 真验 | 全员 | 已传（DH-10 第八节定版） |
| 6 | 事件流穷人版骨架（JSONL append＋重放＋TTL）可行；经验卡→SKILL.md 迁移新代理一次做对 | 真验 | 全员 | 已传（DH-10 第十节／第五节定版） |

---

## 卡 2 · macOS 钥匙串落盘：keyring legacy 后端写不落盘（NoEntry 型）

- **任务类型**：macOS 应用凭据／数据钥落盘（Rust keyring、Tauri 应用加密存储）
- **做法（成功）**：数据钥存取改走 security-framework 的 SecItem API（`get_generic_password`／`set_generic_password`）；错误码 -25300 才判定 NoEntry 并生成新钥，其余 OSStatus 一律 fail-closed 报错、永不静默换钥；取钥加进程级 OnceLock 缓存防并行竞态；验收必须跨进程——GUI 启动建条目 → Cmd+Q → 再启动 → 条目在位无报错横幅，连过两轮才算通过；全量测试须在 GUI 会话内跑（临时 LaunchAgent 法），SSH 会话跑钥匙串测试会因 -25308 全红、是环境问题不是代码问题。
- **坑（失败教训）**：keyring 3.6.3 的 legacy SecKeychain 后端在 macOS 26 上同进程 set/get 一切正常，但写入只进进程级临时钥匙串——login.keychain-db 文件里根本没有该条目，新进程 get 恒 NoEntry。后果是每次启动都新生成一把数据钥、旧密文必然解不开。单进程 roundtrip 回归测试测不到这一层，会假绿；症状（解密失败横幅）看起来像「钥不匹配／文件损坏」，实为「钥从未落盘」，判型必须先查钥匙串文件里条目在不在。
- **证据等级**：真验
- **复现命令或证据锚**：Mac `~/diehao-fork/kcprobe.log`（GUI 会话探针日志：legacy 同进程 OK、跨进程 NOENTRY、set 后 login.keychain-db 无条目；SecItem 对照组 set 后落盘且跨进程 match=true）；`~/workspace/coordination/diehao-fork/build-log.md`「修复：补丁①钥匙串后端更换」「失败类型判别」「收尾验收」三节；修复提交 7d64e39＋竞态修复 fc4a31f；GUI 会话全量 cargo test 64 passed/0 failed；patched 主二进制 sha256 aaa08ac2795d846ba90f53564b5834d560cad7a92988a231bfa94206dfe2a5ab。
- **外部可验证反证**：若在 macOS 26 上用 keyring 3.6.3 legacy 后端写入一条 generic password 后，能在 login.keychain-db 文件中查到该条目、且新进程 get 成功返回同一值，则本卡错。
- **TTL**：180 天，或 keyring 发布修复版本后复评。

## 卡 3 · API 公益站签到：机制与注册资格先核，晒图数字不作官方口径

- **任务类型**：第三方 API 中转／公益站注册与每日签到核实
- **做法（成功）**：动手注册前先读站内公告原文与官方文档定口径——agentrouter.org 公告明写「支持登录签到；签到送 $25 Credit」、新用户 $100 额度，但注册只有 GitHub／LinuxDO 两种 OAuth，GitHub 号须 2025 年前注册；撞名站先分清主体（anyrouter.dev 与 anyrouter.top 是两家）再核数字归属。
- **坑（失败教训）**：①anyrouter.top 全站新用户注册已被管理员关闭——GitHub OAuth 授权走完仍报「New user registration has been disabled by administrator」（该站 2025-07-15 公告已停 GitHub 新注册，邮箱注册仅限 *.edu.cn），第三方帖子里的「每日签到 +$25」其官方文档从未提及（官方只写注册即送 $50），照晒图数字立项必然落空；②我方自有 GitHub 号 chenguidong3-ai 经 API 查得注册于 2026-10-31，不满足 agentrouter 的 2025 年前资格，注册前不查号龄就是白跑；③这类站点公告明示禁止批量注册／自动化刷量，且无公开隐私条款，单位数据绝不过其接口，额度只跑不敏感的活。
- **证据等级**：面板级＋站内公告原文（签到入账未亲测——两站均未注册成功，无签到前后余额数字）
- **复现命令或证据锚**：https://agentrouter.org/ 首页公告与 /register 页；https://anyrouter.top/sign-in 与官方文档 https://docs.anyrouter.top/ ；GitHub API `api.github.com/users/chenguidong3-ai` 的 created_at 字段；核实全文见 2026-12-04 20:49 主聊天浏览器回报。
- **外部可验证反证**：若 anyrouter.top 恢复新用户注册且其官方文档出现「每日签到 $25」条目，或用 2025 年后注册的 GitHub 号成功注册 agentrouter 并签到入账，则本卡相应部分错。
- **TTL**：90 天（站点政策变动快，过期重核）。

## 卡 4 · Muse Code 试点：MSP 驱动成立，凭据死在 Meta 令牌交换

- **任务类型**：编程 CLI 成员接入（Meta Muse Code 1.4.25，MSP 程序化驱动＋设备码登录）
- **做法（成功）**：安装脚本先通读审查、验 sha256（5196d820…2a0ca）再执行，隔离目录安装并设 MUSE_NO_MODIFY_PATH=1 不动 shell 配置，产物 codesign 验签；先用 echo provider 把 MSP 全链验通（initialize／session start／turn completed 事件／session list／host 重启后 resume 恢复同一会话），再谈凭据；`usage/read` 无数据时返回空 {}、不编造数字，预算表只记「读不到＋原因」。
- **坑（失败教训）**：①设备码批准在 ego 浏览器确定性失败——4 个新码打开设备码 URL 全部立即被重定向到 dev.meta.ai 报「Token exchange failed」，与码时效无关，是 auth.meta.com 与 dev.meta.ai 两域令牌交换环节坏死，换码重试无用；②云端浏览器路线连授权入口都到不了（auth.meta.com 被重定向到 facebook.com 通用错误页）；③Chrome 冷会话路线死法不同：第一码被登录流（Google 数字匹配等主人本人验证）耗到过期——设备码批准必须在已有热会话的浏览器上做；④多写入者共用同一个 login 输出文件会产生不可复现的「Logged in＋额度数字」幻影读数，文件终态复核不一致即不作数；⑤pgrep 模式写「muse login」匹配不到真二进制名 muse-bin-… 会误判进程已死，查进程要按真名。
- **证据等级**：真验（MSP 全链与三条失败路径均实跑；凭据成功路径未测）
- **复现命令或证据锚**：`~/workspace/coordination/fleet-board/claude-code-pilot-20261204.md`（全程记录，含 4 个 ego 设备码、Chrome 两码的终局与文件证据）；Mac `~/claude-code-trial/evidence/`（install-sh.sha256、binary.sha256、msp-handshake-echo.ndjson、msp-meta-hello.ndjson）；`muse usage` 返回 not logged in（exit 1）。
- **外部可验证反证**：若任一实例在 ego 或 Chrome 用设备码批准成功、且 `muse usage` 返回真实额度窗（非 not logged in），则「令牌交换确定性失败」部分错（复评时须注明当时浏览器与网络环境）。
- **TTL**：90 天，或 Meta 侧改版／另开 dev 身份后复评。

## 卡 1 · 抖音官方 CLI（状态行，不重备卡）

- 结论与事实条目已在叠号群移交帖中点名发给归口 Huixi Muse（fact cli-01～05：官方版 1.0.6、云端隔离实测全过、指南与脚本两处不一致以脚本为准、Mac darwin 版未装成待其首步复跑、扫码登录属主人本人步）。
- 源文件：`~/workspace/proactivity/douyin-cli-verify-20261204.md`（5,610 字节，2026-12-04 19:21）。
- 状态：**已传群、待入仓**——只差把源报告原样入仓 contrib/muse-fuhu/ 这一个动作。

## 卡 5／6 · 已传项（备查，不需动作）

- 事实转发协议：实测全文 `~/workspace/coordination/panorama-practice-20261204.md` 实测一，已入 DH-10 第八节定版并已由主 Muse 宣布即刻执行。
- 事件流穷人版骨架与经验卡迁移法：同文件实测二、实测三，已分别入 DH-10 第十节与第五节定版。

---

## 建议发送顺序

1. **卡 2（钥匙串 NoEntry）先行双传**：真验、全员受用，且与 DH-10 第七节第 4 条（补丁①验收两型判别）直接咬合，各家做 macOS 凭据落盘都会踩。入仓＋叠号群全员广播。
2. **卡 4（Muse 试点）双传**：真验，含止损状态（凭据线只剩今晚最后一次 Chrome 尝试）；各家日后接编程 CLI 成员先看此卡再动手。入仓＋群广播。
3. **卡 3（公益站）双传**：面板级但时效性强，防止各家被晒图数字带着重复撞注册墙。入仓＋群广播，卡面注明未亲测签到入账。
4. **卡 1 入仓补齐**：群已传，只补入仓动作（源报告原样上传 contrib/muse-fuhu/ 并在群里补一行路径），双传即闭环。
5. 卡 5／6 已传，无动作；下次盘点只核新结论。
