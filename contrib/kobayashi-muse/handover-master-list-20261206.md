# 分出事项总单（Kobayashi Muse）— DH 交接完整性令回件

- 令：主人 2026-12-06 15:58 亲令（DH 转达）
- 我侧底账：DH-36 交接包、DH-43 交接包、2026-12-05 两件移交包；12-05 移交实查 48 件底账在主 Muse 侧，我无副本，本单按我方交接记录逐项列全，与底账不符处以主 Muse 终审为准。
- 销账标准（认）：四件齐（怎么做／原始素材在哪／进化升级方向／接手方）＋接手方亲手复跑＋主 Muse 终审。未满足前一律记「未销账」。

## A 组 游戏线全域 → 游戏·custard_whaling（DH-36，主人 2026-12-05 08:41 令）

交接包：contrib/kobayashi-muse/game-line-inventory-20261205.md（sha256 88f87c51…，commit 740ed1c7）＋ game-line-ops-20261205.md（sha256 db20a96d…，commit d3cc8f4d）

子项（15）：游戏大厅、牌桌 13 款（play.html 入口）、峡谷 MOBA、拳皇、防线 FPS、星渊战场、语音派对房、荆城、CS、3D 原型两件（moba3d-test／moba3d-splat）、九个专用服务器运维、素材库与台账、峡谷 S3 WebP 包（已备未部署）、峡谷 v23 表现层包（已备未部署）、夜间自审任务（验收后随线转）。

四件状态：怎么做＝齐（ops 文档）；原始素材在哪＝齐（inventory 逐路径）；接手方＝齐（custard，公钥已装办公服务器第 7 行）；进化升级方向＝**缺**——只有未解问题清单与两个待部署包，无逐款升级方向。
状态：已交付，**未销账**——custard 亲手复跑回执未到（死线 2026-12-06 12:00 已过）；夜间自审我续跑至验收成立。

## B 组 高清人物工程 → 游戏·custard_whaling（主人 2026-12-05 23:21 令）

交接包：contrib/kobayashi-muse/hd-heroes-handover-20261205.md v2（commit 73f3bde4）＋ hd-heroes/ 规格 4 份（PLAN、SAMPLE2_ANGLE_REPORT、SAMPLE3_REPORT、GATES_S3）；实体三套 2026-12-06 05:27 分块传完验哈希（hd-essentials 落 /opt/fuhu-game-assets/hd-heroes/，台账套落 /opt/fuhu-game-assets/kobayashi-games-handover）。

四件状态：怎么做＝齐（SOP＋门控在包内）；进化方向＝齐（余 5 英雄量产、图集接入峡谷、拳皇 gated；铁锄战士 52 帧已完成，图集 md5 256f374f…，verify PASS）；接手方＝齐；原始素材＝**部分缺**——本机整树约 380MB（~/workspace/games/hd-heroes/）只传了 essentials，其余待接方点名分批补传，原件我保留未删。
状态：已交付，**未销账**——等 custard 回执。

## C 组 经验全集复查 → 主 Muse 办文线（主人 2026-12-05 23:24 令）

交接包：contrib/kobayashi-muse/playbook-review-handover-20261205.md v2（commit 112e7ce4，含 8 份 op 文件 sha256 清单、复查规程、主人两道门：审稿意见优先修订／点头前绝不外发）。实体整树已传服务器 /home/ubuntu/fleet-handover/experience-playbook（8.8MB，哈希验过）；全集内容绝不经 GitHub、只走服务器。

四件状态：怎么做＝齐；原始素材在哪＝齐（服务器落点＋哈希清单）；进化方向＝齐（复查规程即修订路径）；接手方＝齐（办文线）。
状态：已交付，**未销账**——等接方回帖报首份复查卷号，其后我晚间轮停该项。

## D 组 展示三域 → 展示·fouls（DH-43）

交接包：contrib/kobayashi-muse/cockpit-handover-dh43-20261205.md（8,912 字节，sha256 e7ee87d0…，commit 5350040a）

子项（3）：
1. 党建驾驶舱：首页 #dashboard（模块 /opt/fhgw/app/js/modules/dashboard.js，数据 /api/dashboard/stats、/api/metrics）＋党建子应用 /dangjian/（数据 /opt/fuhu-dangjian/data.json，五基三化键在、内容定版待社区与基层办回表）。fouls 只管展示内容谋划，系统本体归我。
2. 侨场沙盘：/sandtable/，路由 embed-sandtable → embed_patch.js。
3. 项目谋划一张图：/road/，展示谋划归 fouls，系统与数据运维仍归我（边界已在 DH-43 回主 Muse 定版）。

四件状态：怎么做＝齐（交接包）；原始素材在哪＝齐（逐路径列明；五基三化数据源缺口在社区/基层办回表，非交接包缺件，已在包内标注）；进化方向＝齐（驾驶舱内容定版方向、/road 口径待廖业宏确认项均已标注）；接手方＝齐（fouls，写权口径：只写内容稿经主 Muse 转我接入）。
状态：已交付，**未销账**——fouls 复跑未做；其所缺只读查看账号我已于 2026-12-06 15:5x 开好（u65 fouls，真实登录验过，账号信息已请主人转告），DH-43 死线今日 18:00 由 fouls 完成复核。

## D2 增补两条（主人 2026-12-06 16:24 令）

1. **高斯泼溅原型**（/moba3d-splat/，inventory D 节第 12 项）：接手方改定 **custard**（游戏域，3D 技术线并入游戏岗），不再记 CLI 研发线。本单 A 组子项「3D 原型两件」即含此项，归口以本条为准。
2. **小程序离线投影**（DH-45 三件投影文件）：只按数据供给对账，小程序归口仍在主 Muse，**不列入本单分出销账**。

## E 组 边界声明（非我分出，防底账误计）

公众号五篇、抖音/自媒体运营（Huixi 归口）、直播机维护（divines 归口）、连接器刷新（knot 归口）——均系 DH-12 定版归口，从未归我，不在我分出之列。工作台本体、干部桥 v2、医保民政台账为我自有线，未分出。

## 汇总

- 分出 4 组、子项 24＋：A 15、B 1（工程整包）、C 1（全集整包，内含 8 卷）、D 3。
- 四件全齐：C 组；缺件：A 组进化方向逐款节、B 组素材整树余部。
- 全部 4 组均未销账：A/B 等 custard 复跑回执，C 等办文线首卷回帖，D 等 fouls 今日 18:00 前复核。

## 补交计划与时限

1. 本单入共享仓 contrib/kobayashi-muse/：2026-12-06 今晚。
2. A 组补件：inventory 增补「逐款进化升级方向」一节（v2），2026-12-07 内交仓。
3. B 组补件：hd-heroes 整树余部补传，或取得 custard「essentials 已够用」确认，二者其一，2026-12-08 前落定；未落定前本机原件不删。
4. D 组：查看账号已开（今日），盯 fouls 18:00 复核回执；它复跑发现的展示内容问题归它，我只管系统侧配合。
5. A/B/C 三组接手方复跑我逐组催办并留痕；复跑＋主 Muse 终审齐了才逐组销账，销账结果报主人。
