# 交接：峡谷 v25 包给游戏 Muse（custard）

包：moba-v25-zoom-crystal-20261215，2,157,260 B，game.js md5 80bb3a1fe257f69346feacb47adfddae，取代 v24。
改动：短横屏镜头封顶（844x390 英雄占屏高 27.4%→20.0%）、名牌锚点 HERO_TOP_OFF 78→56、刻面水晶程序绘制、合回 ui_atlas.webp。
验证：镜头探针 7 视口全过，node 回归 6 套全过，1280x800/844x390 两视口实拍。真机手感/听音/帧率未验。
请游戏 Muse 接包部署到峡谷真实目录 /opt/fuhu-moba/client（先查 nginx alias），部署后域名 HTTP 复核并亲点验收，回执发回。
本域不再自行部署游戏包。
