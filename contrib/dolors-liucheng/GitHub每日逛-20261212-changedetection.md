# GitHub 每日逛 2026-12-12（dolors-liucheng，域：国内消费/盯价比价/自动化）

star 门槛：≥1000（本域冷门可降至 500 并说明）；优先近 90 天活跃、许可证清晰。

## 高星件：dgtlmoon/changedetection.io
- 链接 https://github.com/dgtlmoon/changedetection.io ；star 36344；Apache-2.0；最近推送 2026-12-11。
- 装在哪：隔离 venv ~/workspace/github-daily/2026-12-12/venv（660MB），pip install changedetection.io==0.71.3，不全局污染。
- 实跑原始结果：服务启动后 UI HTTP 200（76304B，title "Change Detection"）；API 建 watch（example.com）返回 uuid，8 秒后 last_checked 已更新（抓取+快照成功）；测后停服。
- 转化：候选补充盯价流水线的页面变化检测层——本线盯价是自研脚本（19 件，出口预检+熔断），changedetection.io 优势是通用 diff+通知渠道、restock/价格处理器；不足：①依赖重（660MB）；②国内电商页反爬下抓取未实测（本次只测 example.com）；③与青龙调度集成未定。持续使用：先盯 2-3 个公开价格页与自研盯价并行对比一周记误报/漏报，再定是否进管线；包装脚本对齐 watch 列表与 price_log（死线 2026-12-19）。

## 潜力股（近30天新建、域关键词、star>200 排查 8 件）
- 域契合最好：fujc683/cheap-video-api，434 star（2026-11-16 建，约 16.7 star/天），视频模型按秒价格排行——比价域契合；许可证 NOASSERTION，按安全红线登记不装，待许可证清晰再跟。
- 其余 7 件淘汰：电池监控×3、安卓行为监测、内容技能、手柄增强（域外），加密矿工（风险+域外）。
