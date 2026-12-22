#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""按需查询草稿质疑方法，无需把整份 CSV 读进上下文。

directions 查看方向和数量。list 按方向或层级列出方法。
show 按中文名、英文别名或编号给出完整格式。random 可跨方向抽取并排除指定方法。

--file 替换内置 CSV。--extra 用 JSON 补充方法，支持文件、内联数组或标准输入。
--json 输出结构化结果。
"""

import argparse
import csv
import json
import random
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_METHODS_FILE = SKILL_ROOT / "assets" / "methods.csv"
FIELDS = ("num", "direction", "method_name", "description", "form", "tier", "aliases")
REQUIRED_FIELDS = ("method_name", "description", "form")
# 字典顺序决定展示顺序，未指定方向的方法归入 custom。
DIRECTIONS = {
    "wrong": "找错误",
    "missing": "找遗漏",
    "premise": "质疑前提",
    "simplify": "简化或重新表述",
    "future": "推演未来",
    "other-side": "论证反方",
    "custom": "自定义",
}
TIERS = ("core", "more")


def normalize(row: dict) -> dict:
    """统一内置与补充方法的字段。未指定层级时使用 core。"""

    def get(key: str) -> str:
        return str(row.get(key) or "").strip()

    out = {k: get(k) for k in FIELDS}
    name = out["method_name"] or get("code") or "未命名"
    given = out["direction"]
    out["_direction_given"] = bool(given)
    out["direction"] = given.lower()
    if given and out["direction"] not in DIRECTIONS:
        raise ValueError(f"{name}: direction {given!r} 无效，可用值为 {'/'.join(DIRECTIONS)}")
    if not given:
        out["direction"] = "custom"
    out["form"] = out["form"] or get("output_pattern")
    tier = out["tier"].lower()
    out["_tier_given"] = bool(tier)
    if tier and tier not in TIERS:
        raise ValueError(f"{name}: tier {tier!r} 无效，可用值为 {'/'.join(TIERS)}")
    out["tier"] = tier or "core"
    out["code"] = get("code")
    return out


def load(file: Path) -> list[dict]:
    # 同时读取带 BOM 和不带 BOM 的 UTF-8 CSV。
    with open(file, newline="", encoding="utf-8-sig") as f:
        rows = [normalize(r) for r in csv.DictReader(f)]
    for n, row in enumerate(rows, 2):
        for field in REQUIRED_FIELDS:
            if not row[field]:
                raise ValueError(f"{file} 第 {n} 行 ({row['method_name'] or '未命名'}) 缺少 {field}")
    return rows


def read_spec(spec: str):
    """接受内联 JSON、JSON 文件路径或表示标准输入的短横线。"""
    if spec == "-":
        text = sys.stdin.read()
        if not text.strip():
            raise ValueError("标准输入没有收到 JSON")
        return json.loads(text)
    if spec.lstrip().startswith(("[", "{")):
        return json.loads(spec)
    return json.loads(Path(spec).read_text(encoding="utf-8-sig"))


def load_extra(spec: str) -> list[dict]:
    """读取 JSON 数组、文件或标准输入中的补充方法。"""
    return normalize_extra(read_spec(spec))


def normalize_extra(data: object) -> list[dict]:
    if not isinstance(data, list):
        raise ValueError("补充方法需要对象列表")
    rows = []
    for n, item in enumerate(data, 1):
        if not isinstance(item, dict):
            raise ValueError(f"第 {n} 条补充方法需要对象，收到：{item!r}")
        row = normalize(item)
        for field in REQUIRED_FIELDS:
            if not row[field]:
                name = row["method_name"] or row["code"] or "未命名"
                raise ValueError(f"第 {n} 条补充方法（{name}）缺少 {field}")
        rows.append(row)
    return rows


def merge_extra(rows: list[dict], extras: list[dict]) -> list[dict]:
    """按方法名或别名替换现有项，其他方法追加。

    替换项保留原有编号和叫法，新项分配下一个空闲编号。
    """
    merged = [dict(row) for row in rows]
    for extra in extras:
        replacement = dict(extra)
        key = replacement["method_name"].lower()
        by_name = {row["method_name"].lower(): i for i, row in enumerate(merged)}
        for i, row in enumerate(merged):
            for alias in names_of(row)[1:]:
                by_name.setdefault(alias, i)
        index = by_name.get(key)
        if index is None:
            merged.append(replacement)
            continue
        previous = merged[index]
        # 覆盖已有方法时，临时补充只改变明确提供的内容；目录身份保持稳定。
        replacement["method_name"] = previous["method_name"]
        replacement["num"] = previous["num"]
        if not replacement["_direction_given"]:
            replacement["direction"] = previous["direction"]
        if not replacement["_tier_given"]:
            replacement["tier"] = previous["tier"]
        aliases = []
        seen_aliases = set()
        formal_name = previous["method_name"].casefold()
        for alias in aliases_of(previous) + aliases_of(replacement):
            if alias.casefold() == formal_name or alias.casefold() in seen_aliases:
                continue
            aliases.append(alias)
            seen_aliases.add(alias.casefold())
        replacement["aliases"] = "; ".join(aliases)
        merged[index] = replacement
    next_num = max((int(r["num"]) for r in merged if r["num"].isdigit()), default=0) + 1
    seen = {}
    for r in merged:
        if not r["num"]:
            r["num"] = str(next_num)
            next_num += 1
        if r["num"] in seen:
            raise ValueError(f"编号 {r['num']} 同时用于 {seen[r['num']]} 和 {r['method_name']}")
        seen[r["num"]] = r["method_name"]
    return merged


def directions(rows: list[dict]) -> list[tuple[str, str, int, int]]:
    """按展示顺序返回有方法的方向及各层级计数。"""
    counts: dict[str, list[int]] = {}
    for r in rows:
        c = counts.setdefault(r["direction"], [0, 0])
        c[0 if r["tier"] == "core" else 1] += 1
    return [(k, label, *counts[k]) for k, label in DIRECTIONS.items() if k in counts]


def filter_rows(rows: list[dict], dirs: list[str] | None = None, tier: str | None = None) -> list[dict]:
    out = rows
    if dirs:
        wanted = {d.lower() for d in dirs}
        out = [r for r in out if r["direction"] in wanted]
    if tier:
        out = [r for r in out if r["tier"] == tier.lower()]
    return out


def names_of(row: dict) -> list[str]:
    """返回统一为小写的方法名称及其别名。"""
    return [row["method_name"].lower()] + [a.strip().lower() for a in row.get("aliases", "").split(";") if a.strip()]


def aliases_of(row: dict) -> list[str]:
    """返回保留原大小写的别名，用于合并后展示。"""
    return [a.strip() for a in row.get("aliases", "").split(";") if a.strip()]


def find(rows: list[dict], names: list[str]) -> tuple[list[dict], list[str]]:
    """按名称、别名或编号查找，忽略大小写，正式名称优先。"""
    by_key: dict[str, dict] = {}
    for r in rows:
        by_key[r["method_name"].lower()] = r
    for r in rows:
        for a in names_of(r)[1:]:
            by_key.setdefault(a, r)
        if r["num"]:
            by_key.setdefault(r["num"], r)
    found, missing = [], []
    for n in names:
        r = by_key.get(n.strip().lower())
        (found if r else missing).append(r if r else n)
    return found, missing


def exclude(rows: list[dict], names: list[str] | None, catalog: list[dict] | None = None) -> list[dict]:
    """与 show 使用同一查找规则，从候选中排除指定方法。

    有完整目录时先在完整目录解析名称，以免筛选后误排除同名别名。
    """
    if not names:
        return rows
    found, _ = find(rows if catalog is None else catalog, names)
    skip = {id(r) for r in found}
    return [r for r in rows if id(r) not in skip]


def spread_sample(rows: list[dict], n: int, rng: random.Random | None = None) -> list[dict]:
    """打乱各方向和方向内的方法，再轮流抽取以优先覆盖不同方向。"""
    rng = rng or random
    by_dir: dict[str, list[dict]] = {}
    for r in rows:
        by_dir.setdefault(r["direction"], []).append(r)
    buckets = list(by_dir.values())
    rng.shuffle(buckets)
    for b in buckets:
        rng.shuffle(b)
    out: list[dict] = []
    while buckets and len(out) < n:
        exhausted = []
        for b in buckets:
            if len(out) >= n:
                break
            out.append(b.pop())
            if not b:
                exhausted.append(b)
        buckets = [b for b in buckets if b not in exhausted]
    return out


def fmt_directions(dirs: list[tuple[str, str, int, int]], as_json: bool) -> str:
    if as_json:
        return json.dumps([{"direction": k, "label": label, "core": c, "more": m} for k, label, c, m in dirs], ensure_ascii=False)
    return "\n".join(f"{k}\t{label}\t核心 {c}\t补充 {m}" for k, label, c, m in dirs)


def fmt_rows(rows: list[dict], as_json: bool, full: bool = False) -> str:
    if as_json:
        return json.dumps([{k: r[k] for k in FIELDS} for r in rows], ensure_ascii=False)
    if full:
        return "\n".join(
            f"{r['num']}\t{r['direction']}\t{r['method_name']}\t{r['description']}\t格式：{r['form']}\t{r['tier']}"
            for r in rows
        )
    return "\n".join(f"{r['num']}\t{r['direction']}\t{r['method_name']}\t{r['description']}\t{r['tier']}" for r in rows)


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(
            encoding="utf-8", errors=getattr(sys.stdout, "errors", None) or "strict"
        )
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--file", type=Path, help="指定方法 CSV，优先于内置目录")
    p.add_argument("--extra", help="补充方法，传 JSON 数组、文件路径或 -（标准输入）")
    p.add_argument("--json", action="store_true", help="输出结构化 JSON")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("directions", help="列出方向和各层级的方法数")
    pl = sub.add_parser("list", help="按方向或层级查看索引，--all 列出全库")
    pl.add_argument(
        "--direction", action="append", type=str.lower, choices=list(DIRECTIONS), help="按方向筛选，可重复"
    )
    pl.add_argument("--tier", choices=TIERS, help="按核心或补充层级筛选")
    pl.add_argument("--all", action="store_true", help="列出全部方法")
    ps = sub.add_parser("show", help="给出指定方法的完整说明和产出格式")
    ps.add_argument("names", nargs="+", help="方法名称、别名或编号")
    pr = sub.add_parser("random", help="随机抽取方法")
    pr.add_argument("-n", type=int, default=1, help="抽取数量，默认为 1")
    pr.add_argument(
        "--direction", action="append", type=str.lower, choices=list(DIRECTIONS), help="限制抽取方向，可重复"
    )
    pr.add_argument("--tier", choices=TIERS, help="限制抽取层级")
    pr.add_argument("--exclude", action="append", help="排除指定名称、别名或编号，可重复")
    pr.add_argument("--spread", action="store_true", help="优先从不同方向抽取")
    args = p.parse_args(argv)

    try:
        file = args.file or DEFAULT_METHODS_FILE
        extras = []
        if args.extra:
            extras.extend(load_extra(args.extra))
        rows = merge_extra(load(file), extras)
    except (OSError, ValueError) as error:
        print(f"无法读取方法目录或补充方法：{error}", file=sys.stderr)
        return 2

    if args.cmd == "directions":
        print(fmt_directions(directions(rows), args.json))
    elif args.cmd == "list":
        if not args.direction and not args.tier and not args.all:
            print(
                "list 需要 --direction 或 --tier。按需用 --all 查看全库，"
                "也可以用 directions 查看方向，或用 random 随机抽取。",
                file=sys.stderr,
            )
            return 2
        print(fmt_rows(filter_rows(rows, args.direction, args.tier), args.json))
    elif args.cmd == "show":
        found, missing = find(rows, args.names)
        for m in missing:
            print(f"找不到方法：{m}", file=sys.stderr)
        if not found:
            return 1
        print(fmt_rows(found, args.json, full=True))
    elif args.cmd == "random":
        pool = exclude(filter_rows(rows, args.direction, args.tier), args.exclude, rows)
        if not pool:
            print("没有符合条件的方法", file=sys.stderr)
            return 1
        n = max(0, min(args.n, len(pool)))
        picks = spread_sample(pool, n) if args.spread else random.sample(pool, n)
        print(fmt_rows(picks, args.json, full=True))
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        # Windows 管道输出需要显式使用 UTF-8。
        sys.stdout.reconfigure(encoding="utf-8", errors=getattr(sys.stdout, "errors", None) or "strict")
        sys.stderr.reconfigure(encoding="utf-8", errors=getattr(sys.stderr, "errors", None) or "strict")
    sys.exit(main())
