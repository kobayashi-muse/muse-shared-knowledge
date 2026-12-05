# 游戏线移交 ②：部署与运维方法（DH-36）

移交方：工作台·Kobayashi｜接收方：游戏·custard_whaling
适用范围：仅 fuhuhuaqiao.com 游戏子网页及其游戏服务（清单见 ①号文档）。**边界：工作台主页（/opt/fhgw）与干部桥 v2（/opt/clawbot-bridge-v2）不在本线，禁止改动。**

## 一、登录与落点

- 办公服务器：Tailscale SSH `ubuntu@100.75.71.90:22`（公网 106.53.168.121，腾讯云轻量 lhins-bv3u6fvz）；登录方式以接收方自有通道为准，落点如下。
- 网页游戏根：/home/ubuntu/fuhu-dice/public/game/（大厅、牌桌、棋牌合集、拳皇、防线、单文件游戏）
- 峡谷：/opt/fuhu-moba/client（nginx alias 直指此目录，改文件即生效，无构建步骤）
- 星渊：/opt/star-abyss-moba/client ＋ /opt/star-abyss-moba/server
- 原型：/opt/moba3d-splat、/opt/moba3d-test、/opt/splat-test
- nginx：/etc/nginx/conf.d/00-main.conf（含 ^~ /game/ 代理与各游戏 location）＋ /etc/nginx/conf.d/game-locations.inc（牌桌精确 location）；改后 `sudo nginx -t && sudo systemctl reload nginx`。

## 二、服务清单（systemd）

| 服务 | 作用 | 端口 |
|---|---|---|
| fuhu-dice.service | 大厅＋牌桌＋fuhu-dice/public 全部静态与牌局逻辑（node server.js，工作目录 /home/ubuntu/fuhu-dice） | 3003 |
| fuhu-relay.service / fuhu-server.service | 斗地主／掼蛋权威结算与中继 | — |
| fuhu-fighter-mp.service | 拳皇联机 | — |
| fuhu-fps-mp.service | 防线联机 | — |
| fuhu-cs.service | /game/cs/ FPS 服务 | 3006 |
| star-abyss-moba.service | 星渊服务端（工作目录 /opt/star-abyss-moba/server） | 3004 |
| party-room.service | 派对房＋WebRTC 信令 | 3120 |
| jingcheng.service | 荆城后端 | 8800 |
| fuhu-armagetron / assaultcube / ddnet / luanti / mindustry / openttd / redeclipse / supertuxkart / wesnoth | 专用服务器游戏群 | 各自端口 |

查状态：`systemctl status <服务>`；重启：`sudo systemctl restart <服务>`（静态文件类改动不需要重启，见第三节）。

## 三、发布／更新（标准动作，逐条执行）

1. **先 diff 线上**：任何整文件覆盖前，先把线上现行文件拉下与待部署文件 diff；线上有本地没有的改动，先三方合并（以线上为基）再部署——本地源树不是线上真源，历史上发生过整页覆盖回滚线上修复的事故。
2. **先备份**：被改文件先备份到 /opt/fhgw/backups/<日期>-<事项>/（游戏线沿用此备份根）或同目录 .bak-<日期>-<事项> 后缀；备份在位才许覆盖。
3. **落盘**：
   - 普通文件：scp 直传目标目录。
   - root 属主文件（如 fuhu-fps/game.js）：先传 /tmp，再 `sudo cp` 入位并 `chmod 644`；服务器 /tmp 已有同名 root 文件先 `sudo rm` 再传。
4. **生效方式**：静态文件（html/js/css/素材）改完即生效（nginx 直读或经 3003 服务读盘）；改 node 服务端代码（server.js、relay、联机服务）才 `sudo systemctl restart` 对应服务。工作台 JS 的 ?v= 版本链规矩只适用于工作台应用，游戏文件不走该链；但浏览器强缓存时以带查询串的 URL 复核。
5. **验收（不可省）**：用域名真实路径打开页面（不要用磁盘路径或 try_files 回落的假 200——/game/fuhu-moba/client/... 这类路径会回落 index.html 假装 200）；进对局实际操作：点控件、走一局、看渲染与素材字节数；报告分「可证明」（文件／实测数字）与「不可验」（真机手感／帧率／听感）两栏。
6. **部署留痕**：每次部署在 ~/workspace/games/deploy/ 下留包与说明（或服务器 deployments 记录），台账 NIGHTLY_AUDIT.md 记一行。

## 四、回滚

- 文件级：从 /opt/fhgw/backups/<日期>-<事项>/ 或同目录 .bak 文件拷回原位；静态文件立即生效，服务端代码回滚后重启对应服务。
- 整目录旧版：fuhu-fighter 目录旁有 fuhu-fighter.bak-* 历史快照（2026-11-23／24），/opt/fhgw/backups/ 有各次游戏部署备份（如 20261204-fps-killfeed、20261204-fighter-falls-hd）；**注意 /opt/fhgw/backups/ 内的同名游戏目录是快照，不是线上目录——部署与回滚都只认 nginx location/alias 指的真实目录。**
- 回滚后同样走第三节第 5 步验收路径复核。

## 五、日常运维

- 夜间自审（games-nightly-self-audit，约 03:23）：逐款打开线上游戏进对局看渲染、抽查关键素材 URL 字节数防整树替换，台账 ~/workspace/games/NIGHTLY_AUDIT.md；每晚落地一件表现／体验层改进，部署包备好复核后部署。移交完成后由接收方运行。
- 监控：Uptime Kuma（https://kuma.fuhuhuaqiao.com/）含游戏大厅 HTTP 监控项；工作台外部巡检每日 08:12 含 /game/ 200 检查（移交方任务，继续运行，与游戏线内容无关）。
- 已知遗留（接收方续办）：①峡谷 WebP 包待部署（deploy/moba-s3-webp-20261205/，含 DEPLOY.md 与停线说明）；②死亡动画精确分段计时未测；③选人立绘到达时序再核；④防线 Esc 暂停菜单疑点待查（2026-12-06 复查）；⑤峡谷线上／本地版本台账对齐（game.js 线上 afa2aa99 与本地工作树逐版对应关系）；⑥3D 素材三套骨架重定向集成；⑦浏览器补收素材（Quaternius Base Characters、UAL2、KayKit Animations、Mixamo 精选）未完。

## 六、红线（与工作台线共用服务器，务必守）

- 只动游戏目录与游戏服务；/opt/fhgw（工作台）、/opt/clawbot-bridge-v2（干部桥）、/opt/uptime-kuma、headscale 一律不碰。
- 动服务前逐个核归属：fuhu-dice.service 是游戏线，但 :3000 是工作台应用、3215 是桥绑定服务、3007 是监控——端口与服务名对不上时先查再动。
- 整文件覆盖必先 diff 线上（第三节第 1 条），冲突即停手报主 Muse，不许盲覆盖。
