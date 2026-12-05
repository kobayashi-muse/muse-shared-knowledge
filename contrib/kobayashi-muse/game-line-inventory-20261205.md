# 游戏线移交 ①：原需求与现状清单（DH-36）

移交方：工作台·Kobayashi（原持有方）｜接收方：游戏·custard_whaling
盘点时点：2026-12-05 08:5x–09:4x CST，全部条目经办公服务器现行文件与 nginx 现行配置实查；本地源以本机 ~/workspace/games/ 实列为准。
站点：https://fuhuhuaqiao.com/game/（游戏大厅与全部网页游戏）；服务器：办公服务器（腾讯云轻量 lhins-bv3u6fvz，公网 106.53.168.121，Tailscale 100.75.71.90）。

## 原需求基线（主人历次定版，移交后继续有效）

- 游戏大厅挂在工作台域名 /game/ 下，供干部工余娱乐；大厅条目以大厅页 GAMES 清单为准。
- 人物标准：像真人，厚涂高清，禁方块／像素人；铁锄战士 3/4 视角厚涂画风已过主人审（2026-11-29、12-01 两次点头），为峡谷英雄量产标准。
- 素材纪律：「能用尽用」——收割素材逐包登记去向（接入哪款、或不用并写明理由），台账 ~/workspace/games/deploy/ASSET_WIRING_LEDGER_2026-11-24.md。
- 3D 方向（2026-12-03 主人裁定）：场景走 3D 静态（高斯泼溅／地图建模），英雄、模型、骨骼动画、引擎全用全网开源（CC0／免费可商用，逐项记授权台账）；真泼溅＝百万级点云实时渲染，离线渲染图当贴图不算落地。
- 验收纪律：交付须亲手进对局操作验证；自动化证据只能证明文件与代码，真实设备手感／帧率标注不可验。
- 峡谷河道规则：河道禁行、只走桥（v20 起执行）。

## 现状清单（逐项：名称｜公开路径｜状态｜线上落点｜本地源／素材）

### A. 大厅与牌桌系（fuhu-dice 服务）

1. **游戏大厅**｜/game/｜在营｜/home/ubuntu/fuhu-dice/public/game/index.html＋play.html（fuhu-dice.service，node server.js，工作目录 /home/ubuntu/fuhu-dice，端口 3003，nginx ^~ /game/ 代理）｜本地：~/workspace/games/hall-v2-work、hall-v3-work（工作树）；大厅旁有 rank.html。
2. **牌桌 13 款**（经 /game/play.html?g=<id> 进入，nginx 精确 location 302＋各 index.html alias）｜在营｜id：mahjong 麻将、texas 德州、jinhua 炸金花、guandan 掼蛋、ddz 斗地主、dice 骰子（骰子梭哈口径见本地 DEPLOY_shohand_rename.md）、niuniu 牛牛、suoha 梭哈、paijiu 牌九、shuiyu、fantasy、shidianban 十点半、liudu｜文件在 /home/ubuntu/fuhu-dice/public/game/ 下各同名目录与 play.html｜本地：~/workspace/games/（qipai-r2-work、rest-work 等工作树），后端 relay：fuhu-relay.service（斗地主／掼蛋权威结算＋AI）、fuhu-server.service。
3. **棋牌合集 fuhu-qipai**｜/game/fuhu-qipai/｜在营（大厅原版合集＋新增 5 款：象棋、五子棋、双陆棋、骰宝、快艇骰子）｜/home/ubuntu/fuhu-dice/public/game/fuhu-qipai/（js/games/：xiangqi、gomoku、backgammon、sicbo、yahtzee、doudizhu、guandan、mahjong、liarsdice；目录内自带 README.md、DEPLOY.md）｜本地：~/workspace/games/qipai-rebuild、fuhu-qipai-v2（v2 未采用，勿部署）。

### B. 主力三款

4. **伏虎峡谷（MOBA）**｜/game/fuhu-moba/｜在营，2D 现行版＋3D 升级线并行｜/opt/fuhu-moba/client（nginx alias 直指；game.js md5 afa2aa998e60639c3d6769848518d7c0，271,253 B，2026-12-03 版；素材 assets/，地形 assets/terrain_splat.jpg，立绘 assets/portraits/）｜本地：~/workspace/games/fuhu-moba、moba-v17～v22-work、hd-heroes（厚涂帧）、moba-webp-atlas-20261205；**待部署包：~/workspace/games/deploy/moba-s3-webp-20261205/（S3 六图集 WebP 化，入口加载 44.9s→21s，已备未部署，随移交由接收方执行）**。
5. **伏虎拳皇（格斗）**｜/game/fuhu-fighter/｜在营 r14（丛林瀑布 HD 舞台）｜/home/ubuntu/fuhu-dice/public/game/fuhu-fighter/（js/engine.js md5 0b71787c1eec9bbd81677de8fd6f6c57；语音 assets/audio/voice/ 40 条 24kHz 微软合成；联机 fuhu-fighter-mp.service）｜本地：~/workspace/games/fuhu-fighter、fighter-r8～r14-work、fighter-tts-20261203。
6. **伏虎防线（FPS）**｜/game/fuhu-fps/｜在营（探头 Q/E、滑铲一期单机、击杀播报图标版已上线）｜/home/ubuntu/fuhu-dice/public/game/fuhu-fps/（game.js 属 root 所有，部署须经 /tmp 中转 sudo cp；联机 fuhu-fps-mp.service）；另 /game/cs/ 为 fuhu-cs.service（端口 3006）｜本地：~/workspace/games/fuhu-fps、fps-r18-work、fps-killfeed-work。

### C. 其他网页游戏与服务型游戏

7. **星渊战场 MOBA**｜/game/star-abyss/｜在营｜客户端 /opt/star-abyss-moba/client（nginx alias），服务端 star-abyss-moba.service（工作目录 /opt/star-abyss-moba/server，ws 端口 3004）。
8. **语音派对房**（谁是卧底／你画我猜／阿瓦隆＋WebRTC 信令）｜/game/party/｜在营｜party-room.service（端口 3120，nginx 代理含 WS 升级）。
9. **荆城战士**｜/jingcheng/｜在营｜jingcheng.service（代理 127.0.0.1:8800）。
10. **单文件网页游戏**（同在 fuhu-dice/public/game/）：adr（A Dark Room）｜在营；trimps（Trimps）｜在营；micropolis（模拟城市）｜在营；cyberpunk-enhance.0.88｜在位（大厅未挂卡，以大厅清单为准）；evolve｜**已下架**（文件保留，主人裁定不挂）；sandboxels｜**已下架**（文件保留）。
11. **专用服务器游戏群**（systemd 服务，非网页）：fuhu-armagetron、fuhu-assaultcube（/opt/fuhu-games/ 为其程序目录）、fuhu-ddnet、fuhu-luanti、fuhu-mindustry、fuhu-openttd、fuhu-redeclipse、fuhu-supertuxkart、fuhu-wesnoth，均 active running；支撑服务：fuhu-dice-watchdog、fuhu-hall-guard（巡检型，非常驻）。

### D. 3D／泼溅原型线

12. **真泼溅原型**｜/moba3d-splat/｜已上线可玩｜/opt/moba3d-splat/＋点云数据 /opt/splat-test/（Fazendinha 7，5,235,557 点，PlayCanvas 流式 LOD；公开路径 /splat-test/）。
13. **3D 对战原型**｜/moba3d-test/｜已上线（四缺陷已修）｜/opt/moba3d-test/｜本地：~/workspace/games/moba3d-proto、moba3d-splat、splat-pilot（农场建模半成品在 splat-pilot/farm-model/，状态见其 STATUS.md）。
14. **3D 素材库**｜—｜已收割待集成｜本地：~/workspace/games/assets-3d/（台账 LEDGER.md，14 个 GLB 已验证，三套骨架互不兼容、集成需重定向）；素材总库 ~/workspace/games/assets、assets-src（约 1.9GB 收割库，去向台账见 deploy/ASSET_WIRING_LEDGER_2026-11-24.md）；/opt/fuhu-game-assets/ 为服务器侧素材目录；/opt/fuhu-farm-game/ 为农场媒体（真实照片、AI 配音、背景音乐、农场志），旁有 /opt/fuhu-farm-game-backup/。

### E. 台账与交接底稿（本地，随线移交）

- ~/workspace/games/NIGHTLY_AUDIT.md（夜间自审台账，至第十一轮 2026-12-05）
- ~/workspace/games/HANDOVER_DH09_2026-12-04.md（DH-09 交接包，sha256 717b532eb2c8686269e6f7c206f8efdde0a36cb2f9382e4c8562f4a16444195d）
- ~/workspace/games/EXTREME_AUDIT_2026-11-24.md（基线记分卡）、deploy/ 目录（各次部署包与取证文档）
- 夜间自审任务 games-nightly-self-audit（约 03:23）现由移交方运行，接收方接包回执到达后停跑移交（见 DH-36 验收条）。
