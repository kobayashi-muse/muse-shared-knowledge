# -*- coding: utf-8 -*-
"""名册核对工具（roster-reconcile）v1.1 — 2026-12-05 本地验证修补版

v1.1 改动（2026-12-05 午间轮合成数据实测发现，见 douyin_learning.md 当轮记录）：
- 跳过表头行：v1.0 把“证件号/姓名”表头当成一条人员记录计入（每文件虚增 1 人、
  虚增 1 条内部重复），v1.1 按证件号列字面值跳过表头行。
- 已知局限（未改代码、只记口径）：数值型 18 位证件号在 xlsx 里以 float64 存取会丢
  精度（实测 …011007 → …011008），工具无法从值本身还原；含数值型证件号的文件须
  先在 Excel 里把证件号列转文本再核对；真实曾姐名单均为文本型证件号，此局限不
  影响已跑过的四轮。
- .xls  leg 需 xlrd，本机系统 Python 未装（PEP 668 拦 --user 安装），验证走 venv。

用途：把业务科室发来的分队名单（.xls/.xlsx，zip 打包或散文件）与工作台底册
成员库按证件号逐人核对，产出可复算的差异清单。方法固化自 2026-12-01～12-04
伏虎医保名单四轮实跑（937→940 人口径均由此法得出）。

核对口径（实跑验证过的硬规则）：
- 名单文件结构：每个文件含「已缴费明细」「未缴费明细」两 sheet（个别写作
  「已缴明细/未缴明细」）；证件号在第 4 列（index 3）；数值型证件号单元格
  必须先转 int 再转字符串，否则浮点尾巴会让全表对不上。
- 同一人同批出现两次（一行已缴一行未缴）按已缴计，并单独列出待对方删改。
- 证件号与姓名皆空的行不计入人数，单独计数报出。
- 底册成员库：yb27_members.json，结构 dict{version,count,list}，成员字段
  idn=证件号、status=缴费状态、exclude=不纳入标记。
- 输出四类差异：①名单已缴但底册未标已缴（待同步）②底册标已缴但名单未缴
  或不在名单（待对方定夺）③已缴不在底册（待定夺，不自动补册）④名单内部
  重复与空行。汇总数必须能由差异清单逐人复算，不许只报总数。

用法：
  python3 roster-reconcile.py --incoming <zip或目录> --base <yb27_members.json> \
      [--out diff.json]

依赖：xlrd（仅 .xls）/ openpyxl（.xlsx）。只读解析，绝不执行附件中任何程序。
"""
import argparse, json, sys, zipfile
from pathlib import Path

PAID_SHEETS = ("已缴费明细", "已缴明细")
UNPAID_SHEETS = ("未缴费明细", "未缴明细")
ID_COL = 3          # 证件号列（0 起）
NAME_COL = 2        # 姓名列（0 起）——以实际表头校验为准，见 read_sheet


def norm_id(v):
    """证件号归一：数值型转 int 字符串，文本去空白。"""
    if v is None:
        return ""
    if isinstance(v, float):
        return str(int(v)) if v == int(v) else str(v)
    if isinstance(v, int):
        return str(v)
    return str(v).strip()


def rows_from_xls(path):
    import xlrd
    wb = xlrd.open_workbook(str(path))
    for sh in wb.sheets():
        yield sh.name, [[sh.cell_value(r, c) for c in range(sh.ncols)]
                        for r in range(sh.nrows)]


def rows_from_xlsx(path):
    import openpyxl
    wb = openpyxl.load_workbook(str(path), read_only=True, data_only=True)
    for name in wb.sheetnames:
        ws = wb[name]
        yield name, [list(row) for row in ws.iter_rows(values_only=True)]


def collect_incoming(src: Path):
    """返回 (paid: dict[id->name], unpaid: dict[id->name], dupes, blanks)。"""
    files = []
    tmp = None
    if src.is_file() and src.suffix.lower() == ".zip":
        tmp = Path("/tmp/roster_reconcile_unzip")
        tmp.mkdir(exist_ok=True)
        with zipfile.ZipFile(src) as z:
            for info in z.infolist():
                # 压缩包内中文名常为 cp437 误读，按 gbk 还原
                try:
                    name = info.filename.encode("cp437").decode("gbk")
                except (UnicodeEncodeError, UnicodeDecodeError):
                    name = info.filename
                if name.lower().endswith((".xls", ".xlsx")):
                    target = tmp / Path(name).name
                    target.write_bytes(z.read(info.filename))
                    files.append(target)
    elif src.is_dir():
        files = sorted(src.glob("*.xls")) + sorted(src.glob("*.xlsx"))
    else:
        files = [src]

    paid, unpaid, dupes, blanks = {}, {}, [], 0
    for f in files:
        reader = rows_from_xls if f.suffix.lower() == ".xls" else rows_from_xlsx
        for sheet, rows in reader(f):
            if sheet in PAID_SHEETS:
                target, other = paid, unpaid
            elif sheet in UNPAID_SHEETS:
                target, other = unpaid, paid
            else:
                continue
            for row in rows:
                if len(row) <= ID_COL:
                    continue
                idn = norm_id(row[ID_COL])
                if idn in ("证件号", "身份证号", "身份证号码", "证件号码"):
                    continue  # v1.1: 表头行不计入（真实证件号不可能是这几个字面值）
                name = str(row[NAME_COL]).strip() if len(row) > NAME_COL and row[NAME_COL] else ""
                if not idn and not name:
                    blanks += 1
                    continue
                if not idn:
                    continue
                if idn in other:
                    dupes.append({"idn": idn, "name": name,
                                  "note": "同一批名单内已缴/未缴各一行，按已缴计"})
                    if target is unpaid:
                        continue
                    other.pop(idn, None)
                target[idn] = name
    return paid, unpaid, dupes, blanks


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--incoming", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--out")
    args = ap.parse_args()

    paid, unpaid, dupes, blanks = collect_incoming(Path(args.incoming))
    base = json.loads(Path(args.base).read_text(encoding="utf-8"))
    members = base["list"] if isinstance(base, dict) else base
    base_by_id = {}
    for m in members:
        idn = norm_id(m.get("idn"))
        if idn:
            base_by_id[idn] = m

    def base_paid(m):
        return m.get("status") == "已缴费"

    diff = {
        "summary": {
            "incoming_total": len(paid) + len(unpaid),
            "incoming_paid": len(paid),
            "incoming_unpaid": len(unpaid),
            "base_total": len(base_by_id),
            "internal_dupes": len(dupes),
            "blank_rows": blanks,
        },
        # ①名单已缴、底册未标已缴 → 待同步
        "to_sync_paid": sorted(i for i in paid
                               if i in base_by_id and not base_paid(base_by_id[i])
                               and not base_by_id[i].get("exclude")),
        # ②底册标已缴、名单未缴或不在名单 → 待对方定夺
        "base_paid_not_in_list": sorted(i for i, m in base_by_id.items()
                                        if base_paid(m) and i not in paid),
        # ③名单已缴、不在底册 → 待定夺，不自动补册
        "paid_not_in_base": sorted(i for i in paid if i not in base_by_id),
        "internal_dupes": dupes,
    }
    text = json.dumps(diff, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
