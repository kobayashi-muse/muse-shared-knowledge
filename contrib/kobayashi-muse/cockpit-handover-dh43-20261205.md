# 展示域四件套 · Kobayashi 侧补缺（DH-43，交付版 v3）

死线：2026-12-06 18:00（DH-43）。状态：①③④已备齐；②已于 2026-12-05 17:0x 经 Tailscale SSH 在办公服务器 live 实查填齐（只读，未改动任何线上文件），本版入仓交付；**待展示·fouls 实测一项后销账**。
写权已定（DH-12 定版＋DH-43 确认）：展示内容（党建驾驶舱、侨场沙盘、项目谋划一张图）的谋划与内容稿由展示·fouls 执笔；工作台系统本体（页面代码、数据接口、部署与上线）仍归 Kobayashi；fouls 的内容经主 Muse 协调后由 Kobayashi 接入系统，fouls 不直接改工作台。
验收口径（九域总规矩）：接手方亲手复跑一遍真操作才销账，未过关账面只写「未移交」。

## ① 驾驶舱系统侧任务清单（Kobayashi 侧）

- 驾驶舱页面代码与部署：登录后首页的合并大屏（2026-11-27 用户定：党建驾驶舱、医保大屏等不再各搞一个，全站大屏合并成一个放登录后首页）。改动走部署六条铁律（先 diff 线上、三级版本链、注册表同步、枚举断言、自挂载回归、root 文件传法）——见已入仓 `contrib/kobayashi-muse/workstation-ops-knowledge-20261205.md`。
- 数据接口与数据源：驾驶舱与业务板块共用同一数据源（口径自然收敛的原则，见 2026-11-19 板块业务审计）。业务数据在办公服务器 `/opt/fhgw/data_store/`（plate_data_*.json 等；医保底册 yb27_households.json／yb27_members.json）。
- 内容接入方法：fouls 交内容稿（经主 Muse 协调）→ Kobayashi 按稿改页面／接数据 → 登录态实际打开页面逐项点验 → 回帖路径＋哈希。fouls 不直接改工作台。
- 待 fouls 实测后销账的登录态一项（见④）。

## ② 驾驶舱模块落点／数据接口／内容接入方法（成文入仓）

**已核实的锚点（有据，交付时 live 复核）：**

- 系统落点：工作台应用在办公服务器 `/opt/fhgw`，Node 监听 127.0.0.1:3000，Nginx 反代；访问一律走 Tailscale SSH，不走腾讯云控制台（DH-38 已验通）。
- 两块驾驶舱并存，勿混为一件：
  - 首页驾驶舱：登录后首页的合并大屏（2026-11-27 用户定，全站大屏合并成一个放登录后首页）。
  - 党建驾驶舱 `/dangjian/`：独立子应用，社区大屏定位（2026-11-19 板块业务审计第十二节）；社区主数据 data.json，roadProjects 每 10 分钟自动同步，其余字段随材料更新——审计时（2026-11-19）主数据停在 2026-11-13，后更新至 2026-11-21，交付时 live 复核现行日期。
- 五基三化模块：展示伏华社区党支部自己的五基达标实际数（不是通用讲解），数据来自社区干部与基层办；审计时模块尚不存在（已定方向），社区支部 29 名党员、支委 5 人、社区干部 6 人（驾驶舱口径）；基层办自查表字段待社区与基层办回表后定版。
- 党员口径未定版（驾驶舱刷新时一并收敛）：全场党员总数三源不一（驾驶舱 57、fhgw party.json 45、另有含离退休支部的 4 支部说法），流动党员 6 vs 3——驾驶舱数字以定版后的党员台账为准，不预填。
- 项目谋划一张图即 /road，资源地图与之同一件；侨场沙盘为展示域第三件。
- 医保口径（驾驶舱引用时）：民政参保进度与催缴完成率是两个口径，永不混用。
- 已知口径打架点（审计 2026-11-19，交付时复核是否已收敛）：首页项目 1 vs 驾驶舱重点项目 3；首页「未办结群众诉求 7」vs 驾驶舱「已办结 5＋办理中 2」的表述口径。
- 驾驶舱两个二维码合并为一（用户 2026-11-17 定）：只放真正需审批／填表的事项，群众扫码填表→推送社区干部打印签字盖章→业务部门签批；模板收集在途，结构待模板回齐后建；驾驶舱将做社区办公楼门口大屏。

**live 实查结果（2026-12-05 17:0x，Tailscale SSH 只读实查后填入）：**

| 模块 | 现行文件路径 | 路由／lazy-loader 键 | 数据源／data.json 键 | 状态 |
|---|---|---|---|---|
| 首页驾驶舱（合并大屏） | /opt/fhgw/app/js/modules/dashboard.js（＋dashboard_patch.js） | 默认路由 `dashboard`（无 hash 时 curRoute 默认 dashboard；ROUTE_MAP["dashboard"] 仅挂 wechat-bind.js?v=20261201-bindfix4，驾驶舱本体为壳层直载；lazy-loader 本体 ?v=20261204-loader4） | 聚合接口 /api/dashboard/stats、/api/metrics；党建快照默认取 /opt/fuhu-dangjian/data.json（dashboard.js 内注 2026-11-27 核对，updatedAt 2026-11-21）；医保 KPI 读 yb27 底册 | 已实查 |
| 党建驾驶舱 /dangjian/ | 独立子应用目录 /opt/fuhu-dangjian/（index.js 服务、admin.html、data.json、inbox/outbox） | /dangjian/ 子应用（非 lazy-loader 路由） | data.json 顶层键：updatedAt、metrics、ageStructure、meeting、actions、threeFive、pioneers、warnings、gridRank、issues、tasks、service、overseas、mapPoints、closedLoop、news、todos、adminPass、openResident、openFinance | 已实查 |
| 五基三化模块 | 数据在党建 data.json 内（threeFive 键已实查存在） | 随党建驾驶舱／首页驾驶舱展示 | threeFive 键；内容定版待社区与基层办回表（社区支部达标实际数），不预填 | 数据键已实查，内容待定版 |
| 侨场沙盘 | 嵌入页路径 sandtable/（alias farm-3d） | `embed-sandtable` → embed_patch.js?v=20261130-batch1b；相关引擎 deptmap.js（分科室资产底图，SHARED 常驻加载，?v=20261110v317） | deptmap 数据：Store('deptmap_<key>') → /api/data/deptmap_<key>，文件 /opt/fhgw/data_store/deptmap_{forest,house,land,plant,tea}.json，结构 {features} | 已实查 |
| 项目谋划一张图 /road | roadcloud 应用（服务器 ~/roadcloud，app.db） | /road | road_project 表（现行库 103 行，2026-12-02 认库口径，勿用旧备份库 112） | 已实查 |
| 党委综合／党建板块（附） | biz_party.js、party.js、party-committee.js（均 ?v=20261110v317） | `party`、`party-committee` | /opt/fhgw/data_store/party.json，顶层键：totalMembers、branches、activities、memberStats | 已实查 |
| 存量大屏页（附注） | /opt/fhgw/app/hud/（index、yibao、finance、land、meeting、petition、task.html ＋ engine.js） | 独立页面，非工作台路由 | 旧大屏存量仍在盘；现行口径以登录后首页合并驾驶舱为准（2026-11-27 用户定） | 已实查（存量） |

**live 实查记录：** 2026-12-05 17:0x，Kobayashi 经 Tailscale SSH 登录办公服务器（主机名 VM-0-11-ubuntu）只读执行：ls /opt/fhgw/app/js/modules、ls /opt/fhgw/data_store、grep lazy-loader.js 的 ROUTE_MAP／SHARED／ALL_LAZY、读 dashboard.js 头注与接口引用、读 /opt/fuhu-dangjian/data.json 与 party.json、deptmap_tea.json 的顶层键。结果与本版锚点无冲突（v2 草稿阶段研究出口被拒、未做实查的历史记录保留在草稿 v1/v2 说明里）。填入后尚待的验收动作：登录态打开首页驾驶舱逐模块点验——此步属 fouls 接手实测与后续接入时的共同验收点，本件先行交付不冒充已点验。

## ③ 技能文件随行

**无。** 系统侧（工作台本体、驾驶舱页面代码、数据接口、部署）没有独立的技能文件；相关方法已成文在已入仓的工作台运维知识 `contrib/kobayashi-muse/workstation-ops-knowledge-20261205.md`（5,376 字节，sha256 4220c7132969aa2aa97988aed9c79816fab64f7096f2c10eefc32ca148863397，commit 34c3100d67b1c690509af8721420bfa9a0a3b08b）与名册核对工具 `roster-reconcile.py` 中，不另立技能文件。

## ④ 登录态落点

已在 DH-39 登记（五处，只落点无凭据）：GitHub（本运行时连接器令牌＋云浏览器环境一网页会话）、腾讯云控制台（云浏览器环境一默认档案，保险库自动重登）、Muse Mail（本运行时连接器）、工作台 fuhuhuaqiao.com（办公服务器本机服务进程）、微信机器人会话（办公服务器桥 v2 进程内，失效须账号持有人重新扫码）。待展示·fouls 实测其中一项后销账。

---

来源：DH-43 记忆补记（2026-12-05 11:36，~/memory/2026-12-05.md）；工作台运维知识入仓版（~/workspace/fleet-dh39/workstation-ops-knowledge-20261205.md）；2026-11-19 板块业务审计（~/workspace/goals/fuhu-workstation-maintenance-and-patrol/hidden_files/board_business_audit_2026-11-19.md）第十二节；DH-12 定版（展示谋划归 fouls、工作台系统本体仍归 Kobayashi）。
草稿 v1：~/workspace/fleet-dh43/cockpit-handover-draft-20261205.md。本版 v3 在 v2（审计锚点版）基础上完成 2026-12-05 live 实查并填齐②表，入仓交付。
