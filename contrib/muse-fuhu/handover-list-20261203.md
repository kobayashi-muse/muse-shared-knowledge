# 定时任务与巡查盘点＋交接清单（2026-12-03）

盘点口径：用户 2026-12-03 11:32–11:39 定版新分工——本助手今后只负责 ①Mac 上办理的事情 ②小说线 ③个人 ClawBot 桥（直播机上，例外留本助手）；直播机其他操作（自媒体三平台制作与运营、登录保活、评论处理等）与办公服务器操作交其他 Muse，本助手对这两台机器只读学习。抖音学习线留本助手、路线改走 Mac ego。

盘点范围：cron.list 全量（含停用）共 34 个用户任务，逐个 cron.view 读正文后分类；另有 hook 1 个（clawbot-inbox）。系统任务 26 个（deterministic-doctor、feed-pulse-00～23、profile-image）与 heartbeat 为运行时托管，不在盘点范围。本清单只盘点、未停用/删除/修改任何任务，处置由主调度审核后执行。

## A 留本助手（25 个 cron ＋ 1 个 hook）

wechat-dzb-patrol-am｜党政办来文全链巡查（上午）｜每日 09:38｜Mac 微信读伏华党政办来文、全链拟办直发、与 Mac 办文引擎协同、台账真源在 Mac｜保留
wechat-dzb-patrol-noon｜党政办来文全链巡查（中午）｜每日约 12:46｜同上（中午场）｜保留
wechat-dzb-patrol-pm｜党政办来文全链巡查（下午）｜每日 15:38｜同上（下午场）｜保留
wechat-dzb-patrol-evening｜党政办来文全链巡查（傍晚）｜每日约 19:00｜同上（傍晚场）｜保留
wechat-dzb-patrol-night｜党政办来文全链巡查（夜间）｜每日约 21:49｜同上（夜间场）｜保留
banwen-watchdog-daily｜办文链看门狗（每日自检）｜每日约 08:20｜只查办文巡查日志新鲜度与五场启用状态、不办文｜保留
clawbot-win-bridge-health｜ClawBot 直播机新桥健康巡查｜每 5 分钟｜查直播机个人桥 polling 新鲜度、异常自愈一次（桥属留本助手的例外）｜保留
clawbot-inbox（hook）｜ClawBot 微信收件唤醒｜每 30 秒轮询｜用户微信新消息到达即唤醒处理、经桥回复｜保留
novel-daily-draft｜小说日更备稿＋质检（每晚）｜每日约 20:30｜番茄小说次日章备稿＋质检，只备稿不发布（发布由主调度走云端浏览器）｜保留
bots-supervision-patrol｜三家研发 AI 盯办巡查｜每 2 小时｜盯 Mac 上 Grok Bot、dsh、WorkBuddy 的在办件、防停摆催办｜保留
miniprogram-review-daily-check｜小程序 2.8.15 审核状态日检｜每日约 09:29｜经 Mac 开发者工具/公众平台只读查审核状态｜保留
miniprogram-workbench-sync-weekly｜小程序与工作台定期同步｜每周一约 10:00｜只读看工作台变化、同步进 Mac 上的小程序真源并提审（工作台侧只读，合新口径）｜保留
daily-storage-cleanup｜每日存储清理｜每日约 22:42｜清云端工作区与 Mac（Downloads、微信备份缓存、磁盘水位监测）｜保留（注：其中 Mac 成片删除前的平台状态核验需读抖音/视频号后台，与 B 线有只读依赖，交接后需对方配合或授权只读查询）
gmail-daily-summary｜每日 Gmail 摘要｜每日约 09:12｜云端只读汇总 chenguidong3@gmail.com 时效邮件｜保留
login-state-cloud-daily｜云端浏览器登录态每日抽查｜每日约 09:25｜云端抽查 GitHub/Ko-fi/Railway 登录态（登录态持久化工程的云端一半）｜保留
shared-knowledge-sync-daily｜共享知识仓每日互查｜每日约 08:15｜只读学对方 Muse 在共享仓的新经验｜保留
muse-xue-xi-tai-daily-refresh｜Muse 学习台同步｜每日约 08:17｜学习台 Space 按台账刷新（space_action）｜保留
pachat-group-check｜Pachat 智能体协作群巡查｜每 30 分钟｜云端浏览器看协作群新消息｜保留
douyin-muse-study-daily｜抖音 Muse 教程闲时学习｜每日约 22:38｜抖音学 Muse 内容、记台账（正文现写云端浏览器路线）｜改路线：按兜底口径改走 Mac ego 实看，线本身保留
nightly-deep-learning｜夜间深学块（全网课程轮转）｜每日约 01:56｜云端全网深学 12 专题、落地留证｜保留（注：正文含抖音/TikTok 视频补细节，若需实看同样改走 Mac、不碰直播机）
weekly-selfcheck-monday｜每周自检｜每周一约 09:41｜复盘上周工作四栏自检｜保留
jxjy-gongxu-yearly-reminder｜继续教育公需科目年度提醒｜每年 5 月 1 日约 10:15｜纯提醒用户本人学考公需科目｜保留
xuefa-exam-reminder-20261220｜学法用法考试截止提醒｜一次性 2026-12-20 09:00｜纯提醒用户本人完成考试｜保留
shoe-order-delivery-check-20261123｜足力健鞋单送达核查｜一次性 2026-11-23（已触发、已停用）｜鞋单已签收结案，任务使命完成｜建议删除归档
serv00-approval-watch｜Serv00 审核结果巡查｜每 6 小时（已停用）｜Serv00 线已关闭、正文自带终局口径｜建议删除归档
feiyu-live-daily-polish｜肥鱼克隆直播每日打磨审计｜每日约 11:20（已停用）｜标的在 Mac，但虚拟直播线已整体关闭、任务停用中｜建议删除归档

## B 交出（归其他 Muse，共 7 个）

wechat-login-keepalive｜微信三平台登录保活巡查（直播机）｜每 4 小时｜启用中｜经 RDP 进直播机 ego 给视频号/公众号/抖音做轻活动保活＋状态核验｜停用待交接
social-comment-patrol｜自媒体评论巡查与自动回复｜每 3 小时｜启用中｜三平台评论巡查、自动回复、敏感评论收集上报｜停用待交接
social-trend-daily｜自媒体每日热点研判与内容排期｜每日约 08:38｜启用中｜三平台热点选题、内容生产、经直播机排期发表｜停用待交接
gongzhonghao-agu-schedule-20261205｜公众号 A 股篇设定时 12-11 20:30｜一次性 2026-12-05 约 10:40｜待触发｜给 A 股篇草稿设 2026-12-11 20:30 定时＋群发通知并核验｜停用待交接（或经对方确认后由对方重建，勿两边都跑）
w5d1-annotation-precheck-20261212｜视频号 W5D1 AI 标注播出前复核｜一次性 2026-12-12 约 09:00｜待触发｜重开 W5D1 定时帖编辑页核 AI 标注是否落库、未落则补选重存｜停用待交接
w5d1-annotation-postcheck-20261212｜视频号 W5D1 AI 标注播出后核验｜一次性 2026-12-12 约 20:00｜待触发｜W5D1 发表后核公开面平台标注是否可见｜停用待交接
social-v2-postpublish-cleanup｜v2 成片发布后逐条清理本地文件｜每日约 20:38（已停用）｜清云端 social-ops 与 Mac Downloads 的 v2/v3 成片副本，9 条全清后原约定自删任务｜停用待交接（收官状态待对方核对后决定删除或续跑）

### B 节对方接手须知（各线当前状态）

- 公众号排期：车企篇《魏建军谈车企需补贴站着，这话到底什么意思》12-09 20:30 定时**未设成**——原一次性任务 gongzhonghao-cheqi-schedule-20261203 已于今日（12-03）10:40 触发执行，因直播机桌面被另一 RDP 会话占用＋公众号掉登录而停手，任务已消耗、不在任务列表内，接手方须重新设该篇定时；A 股篇待 12-05 设 12-11 20:30 定时（见 B 清单内 runonce，归属须先对齐）；雪假篇 12-04 20:30、华为篇 12-07 20:30 定时已在位，发表后逐篇核公开面；胖东来篇公众号标题原文仍待抄发表记录定案。
- 视频号 AI 标注：网页端标注不落库——12-10～12-13 四条定时帖标注栏全空、补选发表两次仍不存，11-30 已发表帖公开面无平台标注（只有画面内烧录字样）；补救走 N33 方案（下一批改即时发表实测落库、已排四条发表后逐条核公开面补标）；W5D1 暖冬篇（12-12 发表）的预检与播后核查两个 runonce 在 B 清单内。
- 抖音：W5D1 热门榜 BGM「命苦（剪辑版）」未真正挂上、成片为原声（违反「无 BGM 不排」口径），12-12 前继续试补，试挂日志在 ~/workspace/social-ops/w5d1-bgm-trial-log.md；2021 年段评论尾巴待补核（N35，关闭评审日 2026-12-09）。
- 评论线：social-comment-patrol 每 3 小时在跑；已核实带评论作品共 5 条已全部处理，仅剩抖音 2021 年段尾巴；评论自动回复的引擎级验收（#17）仍未过。
- 热点排期线：social-trend-daily 每日约 08:38 在跑，管三平台选题、生产与排期；**2026-12-03 今日轮已跑完、结果未完成**：W5D4《华为加工资》成片已做好（64 秒），但三平台都没排上——视频号和公众号登录掉了，抖音表单填了一半就断了；欠着：抖音 W5D3（12-14）、W5D4 视频号和抖音（12-15）、公众号 5 篇草稿待设时；车企篇草稿缺两张图，设定时前先补。接手方续跑。
- 登录保活与登录态工程：wechat-login-keepalive 每 4 小时在跑，是登录态持久化工程 7 天观察期（2026-12-02 起）的一半；工程另一半（云端抽查 login-state-cloud-daily）留本助手，观察记录同写 ~/workspace/coordination/login-persistence-20261202/checks.log，验收（视频号掉线 ≤1、扫码打扰目标 0）需两边数据合并判定，交接时须对齐。2026-12-03 视频号、抖音曾掉线，已于当日 07:13 经桌面直扫恢复。
- 成片清理：social-v2-postpublish-cleanup 已停用；9 条 v2/v3 成片（D1–D7、W2D1、W2D2）的本地清理是否全部收官未在本盘点内核实，接手方先查 ~/workspace/social-ops/cleanup-state.json 再定删除或续跑。

## C 说不清归属（2 个）

ego-weixin-keepalive｜ego 微信后台保活与授权自检｜每 6 小时（已停用）｜在 Mac ego 里给视频号/公众号后台做登录保活＋微信授权小窗自检｜疑问：职能属自媒体登录保活（B 线），但操作对象是 Mac ego、且已被直播机版 wechat-login-keepalive 取代并停用——随 B 线移交，还是直接删除归档？
supabase-fuhu-keepalive｜Supabase fuhu-free 保活 ping｜每 3 天｜启用中｜对云端 Supabase 项目 REST 端点发只读请求防闲置暂停，不操作任何机器｜疑问：新分工未覆盖纯云端服务保活的归属；且该项目当前疑似已被暂停（端点不可达、ping 持续失败，恢复须用户进控制台确认），项目本身归哪条线管待定。

## 附注

- 今日（2026-12-03）已触发并消耗、不再出现在任务列表的两个一次性任务：freeze-human-service-20261203（Freeze 独家代理人工客服跟进，走 Mac Chrome，结果已回主聊天）、gongzhonghao-cheqi-schedule-20261203（见 B 节须知）。前者所属的 Freeze/汽水音乐发行线走 Mac 操作，其长期归属不在本盘点范围，请主调度另行定。
- 本盘点未对任何 cron/hook 做停用、删除或修改；A 节三项「建议删除归档」与 B、C 各项处置均待主调度审核后执行。

## 处置执行记录（主调度 2026-12-03 11:4x 审核后执行）

- B 交出 6 个启用中/待触发任务已全部停用（enabled=false，定义保留备查）：wechat-login-keepalive、social-comment-patrol、social-trend-daily、gongzhonghao-agu-schedule-20261205、w5d1-annotation-precheck-20261212、w5d1-annotation-postcheck-20261212。其中 wechat-login-keepalive 与 social-trend-daily 停用时各有一轮在跑（保活巡查、W5D4 发表），按「在跑的跑完为止」未中断在跑轮次，停用只挡后续轮次。social-v2-postpublish-cleanup 原已停用，未动。
- A 节残件 3 个已删除归档：shoe-order-delivery-check-20261123、serv00-approval-watch、feiyu-live-daily-polish。
- C1 ego-weixin-keepalive（已停用、已被直播机版保活取代）：已删除归档，不随 B 移交。
- C2 supabase-fuhu-keepalive：主调度裁定留本助手——纯云端只读 ping、不操作任何机器，不属新分工划走的范围；项目恢复一事仍挂用户待办（blocked）。
- A 节路线修订已执行：douyin-muse-study-daily 正文改为「云端浏览器先试→Mac ego 实看→不许用直播机」；nightly-deep-learning 正文第 2 步同步加同一路线注。
- Freeze 发行线（走 Mac Chrome 操作）按「Mac 上的事情」口径留本助手，无需另定。
