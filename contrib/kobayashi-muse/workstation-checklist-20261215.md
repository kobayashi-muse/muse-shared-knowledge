# 工作台逐板块亲用清单（2026-12-15 06:33 现查，死线今晚20:00）

亲用结论先说：子代理无 live browser，登录态逐板块点开/试填/截图亲用未做，干部真用证据无。下表是服务器实查（模块/路由/数据键）+真站 curl 复核，不冒充亲用。今晚20:00前须主聊天浏览器登录态逐板块亲点补齐。

## 资产实查
- 主机 VM-0-11-ubuntu，/opt/fhgw/app，modules 129项，data_store 236项，空数据键69个。
- 路由约96个（ROUTE_MAP），含 embed-* 13个、gf-*/za-* 网格类约20个。

## 逐板块（可用/打回以数据实况判，亲用未验）
| 板块 | 路由 | 数据实况 | 判定 |
|---|---|---|---|
| 首页/驾驶舱 | dashboard | cadre-today面板已上，loader16/ct2 | 待亲验 |
| 党政办综合 | general-management | 年报/医疗互助到期件已入面板 | 待亲验 |
| 医保催缴 | yb-collect/jk-yb | 947=757+190，75人未并册 | 数据对齐，待亲验 |
| 民政 | civil-affairs | plate 947/757/190/79.9%，备注12-11 | 数据对齐，待亲验 |
| 一氧化碳 | gf-co/za-co | 34条，checks全空，sign真0，0/861 | 打回：回表0 |
| 财务 | finance | fi_acct/fi_budget/fi_expense/fi_recurring 全空键，挂账256行未入数据键 | 打回：空壳+挂账未上板 |
| 项目 | project | pmg_projects 2条，project_records 1条 | 打回：数据太薄 |
| 基层办/党建 | party/organization-party | 培训90学时等材料 | 待亲验 |
| 应急 | emergency | 卫星电话名单未摸，面板已加 | 待亲验 |
| 其余约85路由 | 见ROUTE_MAP | 69空键分布其间 | 未逐个亲用，打回待验 |

## 垃圾清理（改前备份 /opt/fhgw/backups/rectify-20261215-0633）
移出web根8处：bak_20250928_fixed、bak_v44_shells、deptmap.js.20261119-ui-loading、emergency.js.bak-*、general-management.js.bak-*、yb-collect.js.272bak、lazy-loader.js.bak-* x2。复核：modules下bak清零；旧bak URL回首页HTML 31902字节=SPA回落假200，文件已不在。
未清：69空数据键对应空板块未逐个下线（怕误伤干部在用入口），今晚亲验后逐个定删/留。

## 按干部材料改动
- cadre-today补2件：医疗互助培训人选（党政办）、卫星电话名单（应急），模块sha256 e9bbbbc72181f8b34961b51ec66504af76ef0d7dfb9decef0387e18ed0a2a016
- 版本链：loader15->loader16，ct1->ct2，index sha256 7278ed8ca4fdd0d63c3d47de5d32b13e2180129e0cf9035d86c788a3e11b3db3
- 真站curl：首页含loader16/ct2，新模块含医疗互助/卫星电话2处。

## 主链分段计时
最慢回执段（干部确认/回表等待），改进同轮化：发送同轮登记回执+到期面板盯办，首跑42分钟，复测新数无，未验落地。

## 未验明说
登录态亲用、试填、打印、干部真用证据：无。今晚20:00前主聊天亲点逐板块补证据，拿不出不报完善。
