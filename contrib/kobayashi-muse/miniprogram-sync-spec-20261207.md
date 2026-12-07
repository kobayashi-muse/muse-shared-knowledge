# 小程序 ↔ 工作台数据双向同步口径（工作台侧）

- 出具：工作台·Kobayashi（fuhuhuaqiao.com 工作台维护方），2026-12-07 17:3x
- 依据：主人 2026-12-07 17:25 硬要求「小程序与工作台数据实时双向同步」
- 状态：工作台侧三件已办两件——①②口径在本文件；③缺键已建（见 §5）。小程序侧按本口径开放写回，先试点一个板块再全量。

## 0. 总原则与键名纠正

- 两边读写同一个 data_store、同一套接口：读 `GET /api/data/all` 或 `GET /api/data/<key>`，写 `POST /api/data/<key>`（均需工作台登录令牌）。写是整键提交，服务端每次写自动留旧值滚动备份（每键 5 份）并记审计日志。
- **键名先对齐**：不存在 `gf-drown`、`gf-prevent`、`gf-co` 这三个键。真实键名是 `gf_items_gf-drown`、`gf_items_gf-prevent`、`gf_items_gf-co`。小程序若按短名读，永远读不到数——「gf-co 的键是空的」一半是键名对不上；另一半是 `gf_items_gf-co` 目前确实是空数组（尚无任何端录入过一氧化碳流水，数据只在干部纸表和照片里，这正是要打通写回的原因）。

## 1. 可写键清单（白名单）

| 键 | 内容 | 写入纪律 |
|---|---|---|
| `gf_items_<route>` | 各网格板块事项流水（数组） | 只增、不删、不改旧条；见 §2、§3 |
| `gf_evt_<route>` | 事项台账（数组），如 `gf_evt_evt-straw` 秸秆禁烧、`gf_evt_evt-petition` | 按 id 逐条合并；删除置 status='已取消' |
| `gf_changes` | 统一变更日志（数组） | 只追加；每次状态变更必写一条 |
| `gf_na_<route>` | 不适用名单（数组） | 只追加，按 refId 唯一 |

已存在的 gf_items 键：`gf_items_gf-co`（一氧化碳）、`gf_items_gf-dispute`（矛盾纠纷）、`gf_items_gf-housing`（住房安全检查）、`gf_items_gf-pension`（养老待遇资格认证）、`gf_items_gf-drown`（防溺水，新建）、`gf_items_gf-prevent`（命案预防走访，新建）。其余网格板块同规范；新板块键不存在时先报工作台侧建键，不要自创键名。

**只读键（本期不写）**：`yb27_households`、`yb27_members`（医保底册——工作台有专门写路径，服务端另有防毁拦截与已缴数回退审计，写回另行对齐，不在本期）、`yb27_keypersons`、`gf_units`、`gf_verify`、`gf_line_tasks`、`users`、`sessions`，以及一切未列入白名单的键。

## 2. 记录字段口径

### 2.1 通用字段（每条 gf_items 流水必备，写入端补齐）

- `id`：字符串，全局唯一。格式＝前缀＋`Date.now().toString(36)` 大写＋随机后缀。工作台用 `GF…`；**小程序请用 `MP…` 前缀**并加 4 位随机 base36 后缀，防同毫秒撞号。
- `refId`：户级板块＝户 id（hid，与 `yb27_households` 同一口径）；人级板块＝成员 id（mid）。
- `date`：`'YYYY-MM-DD'`。`at`：写入时刻 `'YYYY-MM-DD HH:mm:ss'`（本地时间，与工作台 nowT() 同格式）。
- `by`：实际操作干部姓名（与工作台账号姓名一致，不许写系统名/机器人名）。
- `src`：小程序写入的记录加 `'mp'`，工作台不加，便于溯源与对账。
- 数组顺序：最新在前（unshift）。**状态推导规则：同一 refId 取最新一条流水为现行状态，历史流水不改不动。**

### 2.2 各板块专有字段

- **gf-co 一氧化碳**（户级，kind 恒为 `'co'`）：`checker` 检查人、`st` 状态（已排查无隐患／有隐患待整改／已整改销号／到户不遇／长期在外 等，以板块表单选项为准）、`result` 同 st、`prevSt` 上一状态、`fen/team/hz/cadre` 户信息快照、`gasWay/gasCo/gasTel` 供气方式/燃气公司/订气电话、`rent`、`diff[]` 困难人群、`appType/appModel/appMaker/appBuy/appChan` 燃气器具、`checks{项号1–15:'合格'|'不合格'|'不适用'}`、`checkNotes{项号:备注}`、`sign` 布尔（住户签字）、`hazard` 布尔（有无不合格项）、`hazardText/hazardExtra`、`measures[]` 当场措施、`measureDate`、`stopGas` 布尔、`stopDate/resumeDate`、`fix/fixDate` 整改、`track`、`poison`、`photos[]` 佐证图片、`note`。
  硬校验（与工作台同口径，缺一不许提交）：标已排查类状态时——①15 项逐项必须有结论；②`photos` 非空（无佐证图片不算完成）；③`sign=true`。另：有不合格项（hazard=true）不许标「已排查无隐患」，须标「有隐患待整改」；无不合格项不许标「有隐患待整改」；不合格项必须有 checkNotes。
- **gf-drown 防溺水**（人级，对象 16 岁以下）：通用勾选记录 `{refId: mid, result:'已巡访', memMid, mName}`＋通用字段。
- **gf-prevent 命案预防走访**（人级）：`{refId: mid, name, fen, team, date, result: 走访状态, note, why?}`＋通用字段。
- **gf-dispute 矛盾纠纷**（户级）：kind='check' 时 `{kind:'check', refId: hid, date, fen, team, result:'无纠纷'}`；kind='case' 时 `{kind:'case', refId: hid, date, fen, team, type 纠纷类型, risk:'低'|'中'|'高', status 化解状态, desc 简述（必填）, measure 化解措施, why?}`（risk='高' 时 why 自动为「高风险纠纷，须当天报综治办」）。纪律：流水当日录入、不可补录、不可删除。
- **gf-pension 养老待遇资格认证**（人级）：`{refId: mid, name, fen, team, date, certStatus:'未认证'|'已认证'|'无法联系'|'逾期停发风险', note, certDate?, certWay?, certNo?}`；certStatus='已认证' 时 certNo 必填（认证截图/回执编号留痕）。
- **gf-housing 住房安全检查**（户级）：`{refId: hid, date, checks{检查项key:true}, hazard 布尔, photoNo, fixStatus?, fixDue?, fix?}`；hazard 且 fixStatus='整改中' 未填 fixDue 时默认 7 天。
- **gf_evt_\* 事项台账**：`{id:'EV…', title, date, type 类别, fen, team, cadre 责任人, status:'待办'|'进行中'|'已完成'|'已取消', note, at, by}`。
- **gf_changes 变更日志**：`{id:'GC…', t 时刻, by, plate 板块名, refId, op 操作, old 旧值, now 新值, why 原因}`。
- **gf_na_\* 不适用**：`{refId, reason, note, at, by}`（无 id，按 refId 唯一）。

## 3. 并发与覆盖规则（两边同时改听谁的）

1. **服务端是唯一真源。** 写前必须先 GET 最新值，在最新值上合并，再整键 POST；严禁用本地旧快照整键覆盖。
2. **流水类**（gf_items_\*、gf_changes、gf_na_\*）：按 id 合并并集（gf_na 按 refId）。同一 id 两边内容不一致时**以服务端已存版本为准（先写者胜）**，差异另写一条 gf_changes 说明。POST 后条数不得少于写前服务端条数——少了立即停写、重新拉取合并，不许硬写（防整键冲掉对方刚写的新数据）。
3. **台账类**（gf_evt_\*）：按 id 逐条合并；同一条两边都改，以 `at` 较新者胜；不许物理删除，置 status='已取消'。
4. **状态变更必留痕**：任何状态改动同时追加一条 gf_changes（谁、何时、从什么改成什么、为什么），与工作台口径一致。
5. 服务端每次 POST 自动备份旧值（每键最近 5 份）并记审计，真撞坏可回滚；但回滚是事故手段，不许当常规流程依赖。

## 4. 试点建议

先试点 **gf-co（一氧化碳）**：字段最全、校验最严（照片＋签字＋15 项），跑通它，其余板块都是子集。验收顺序：①小程序按本口径写 1 条测试流水 → 工作台网页端实读确认看得见；②工作台网页端登记 1 条 → 小程序端读到；③双向各验一条后，再全量开放其余白名单键。

## 5. 工作台侧已办（③缺键）

- `gf_items_gf-drown`、`gf_items_gf-prevent`：2026-12-07 17:29 已建，空数组 `[]`，已回读验证。
- `gf_items_gf-co`：2026-12-01 已存在（非新建），当前 `[]`。
- `gf_changes.json`：原为 `{"value":[]}` 包裹形（内里本为空、无数据），已顺带规范为纯数组 `[]`——该键与 gf_items 同理只认纯数组，包裹形会被读成空。

（本文件只含数据结构与口径，不含任何业务数据。）
