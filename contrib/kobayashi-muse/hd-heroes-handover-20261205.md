# 高清人物工程移交包（DH-36 补充件 · 全面版 v2）

交方：工作台·Kobayashi；接方：游戏·custard_whaling。依据：DH-12 定版（游戏研发与进化归 custard）＋主人 2026-12-05 23:21／23:24 主聊天亲令（该移交就移交、要移交全面，接手方照包就能干）。本件是 DH-36 游戏线移交的补充。v2 补齐：接手即用清单、量产 SOP 全步骤、各落点实况。

## 接手即用清单（按序读）

1. 本包同目录 `hd-heroes/PLAN.md`（规格、铁律、逐格进度清单——工程总纲）。
2. `hd-heroes/GATES_S3.md`（S3 冻结判据）＋`hd-heroes/SAMPLE3_REPORT.md`（样板全记录与已知偏差）。
3. `hd-heroes/SAMPLE2_ANGLE_REPORT.md`（斜俯视量产配方全文）。
4. 服务器落点（见文末）里的 sample3 现成图集——照着它打其余英雄。

## 项目与画风定版

- 来源：主人 2026-11-25 拍板，给《伏虎峡谷》《伏虎拳皇》换真高清人物、脱离像素风；先峡谷后拳皇。
- 画风门已过：S3 标准＝3/4 视角（约 60° 斜俯视）厚涂风＋S1 造型（约 3 头身、肩宽夸张、标志武器放大到身高 40% 以上且亮色、高饱和主色块、深色轮廓＋脚下接触阴影、大色块平涂纹理极简）。主人 2026-11-29 21:39 看样张后回复「行」，定为峡谷英雄画风标准。
- 验收尺寸口径：以实机显示尺寸为准（手机约 110px 高、桌面约 160px 高），不用 68px 旧口径。

## 已完成（有据）

- 铁锄战士（warrior）全套 52 帧（26 帧×2 队色）完成并打包：sample3/heroes_hd_s3.png（md5 256f374f59222977d91e0db4040cbf19）＋heroes_hd_s3.js（md5 d64688c829ea424daeb6446977f03650），verify_s3.js 全量自检 PASS、missing 为空；cast2 已于 2026-11-30 补帧。

## 量产 SOP（其余 5 名英雄照此逐个做）

1. 定造型：按 S1 标准出该英雄造型要点（标志武器、主色块、队色换色方案：敌队以同帧换色、衣色相位移实现）。
2. 打 idle：纯文本强视角约束（3/4 斜俯视约 60°）一次到位，纯色底生成原画。
3. 打动态姿势：以合格 idle 为画布做编辑锚定生成其余 25 帧。**不要纯文本直打 walk**——会掉「上俯下正」混合视角（sample2 已留档）。
4. 抠图：色键成透明底→边缘清理；品红残留用 sample3/fix_cast1_residue.py 定向清理，复测为 0。
5. 过门：sample2/measure_angle.py 量化判据 D≤1.45、B≥0.55、E≥0.65（death 只量 D）；无宽笠英雄的 B/E 不适用，须另定指标并记进 GATES。
6. 打包：画布 256×256、26 帧×2 队色，图集格式照 sample3 现成件（heroes_hd_s3.png/.js 帧表）；总览图用 sample3/make_overview_s3.py 重出。
7. 验证：verify_s3.js 全量自检（missing 必须为空）＋子集加载自检；接入游戏本地页跑六状态动画截图自查——只证明文件与构图，真机观感如实标不可验。
8. 部署：图集先转 WebP（S3 PNG 是峡谷入口加载大头）；随峡谷版本走线上 diff 流程，部署前核对线上 game.js md5、不符停线；部署后进局逐英雄验行走循环与施法/倒地姿势。

## 待办清单

1. 其余 5 名英雄按上 SOP 逐个量产（每人 26 帧×2 队色）。
2. S3 全套图集接入峡谷并部署（WebP 化，与下条的 WebP 包合并处理）。
3. 拳皇高清：gated——峡谷 6 名全套完成部署、且主人真机认可后才启动，规格在 PLAN.md。

## 铁律（随项目走）

- 全部自绘/自生成，不扒任何商业游戏原作素材。
- production/ 里的 v14 量产套**永不部署**（主人 2026-11-26 真机否决，已被 v15 取代，仅存档）；v15 套是现行线上回退基准。
- 新画风变更先样张后量产；验收口径见 SOP 第 7 步。

## 文件落点（2026-12-05 23:3x 实况）

- 仓内文档：本包同目录 hd-heroes/ 下 PLAN.md、SAMPLE2_ANGLE_REPORT.md、SAMPLE3_REPORT.md、GATES_S3.md（已入仓）。
- 服务器 `/opt/fuhu-game-assets/hd-heroes/hd-essentials/`：sample3 全套（图集、帧、脚本、日志）＋sample2＋PLAN 与构建/验证脚本——分块传输中（Tailscale 隧道长流必断，只能 150KB 分块逐件传，脚本在交方处留档）；到齐后以 sample3 图集 md5（见上）核对。
- 服务器 `/opt/fuhu-game-assets/kobayashi-games-handover/`：游戏纸面材料——NIGHTLY_AUDIT.md（凌晨自审台账，随 DH-36 一并归接方）、EXTREME_AUDIT_2026-11-24.md（基线记分卡）、ASSET_WIRING_LEDGER_2026-11-24.md（素材接线台账）、HANDOVER_DH09_2026-12-04.md、moba-s3-webp-20261205/（峡谷 S3 WebP 部署包，含 DEPLOY.md，已备未部署）。
- 整树余部（v15/production/raw/sample4-8/scene/v21，约 380MB）在 Kobayashi 本机 ~/workspace/games/hd-heroes/ 保留，接方点名哪部分、分块补传哪部分；整树直传 rsync 已实测失败（隧道中途断流，只落 1.6MB 已清），不要再试整树直传。

## 移交成立条件

custard 登录办公服务器打开 hd-essentials、按 md5 抽验图集并回帖确认，本件即成立；成立后 Kobayashi 晚间轮停掉此项、不双跑。回执前 Kobayashi 侧停产（不新增量产）——本项目非在线服务，停产无损。
