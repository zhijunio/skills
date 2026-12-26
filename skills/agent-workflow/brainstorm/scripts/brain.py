#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# ///
"""按需查询 CSV 技法库，或生成可离线使用的选择器。

categories 查看类别及数量。list 和 random 支持按类别、目标和参与方式筛选。
list --all 列出全部。show 读取指定技法及其可选详情。html --out 生成页面。
用 --extra 合并 JSON 技法，用 --json 获取结构化结果。
"""

import argparse
import csv
import hashlib
import html
import json
import random
import re
import sys
from pathlib import Path

DEFAULT_FILE = Path(__file__).resolve().parent.parent / "assets" / "brain-methods.csv"
FIELDS = ("category", "technique_name", "description", "detail", "provenance", "good_for", "audience", "display_name")
# Optional columns beyond the original four — absent in older CSVs and in --extra
# overlays, so always read through .get/setdefault. `provenance` (classic|signature|
# playful) drives the "Proven & Professional" lead group; `good_for` (a |-separated
# list of goal tags) and `audience` (solo|group|either) support optional filters.

REQUIRED_FIELDS = ("category", "technique_name", "description")


def load(file: Path) -> list[dict]:
    # utf-8-sig: tolerate BOM-prefixed catalogs (Excel "CSV UTF-8", Notepad)
    with open(file, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in FIELDS:
            r.setdefault(k, "")
            r[k] = (r.get(k) or "").strip()
    return rows


def load_extra(file: Path) -> list[dict]:
    """Merge-in techniques from a JSON overlay — a list of
    {category, technique_name, description[, detail]} objects. This is how
    an overlay becomes available across every subcommand
    (categories/list/random/show/html)."""
    data = json.loads(file.read_text(encoding="utf-8-sig"))
    if not isinstance(data, list):
        raise ValueError("--extra 必须是 JSON 对象数组")
    rows = []
    for n, item in enumerate(data, 1):
        if not isinstance(item, dict):
            raise ValueError(f"--extra 的每一项必须是 JSON 对象，收到：{item!r}")
        row = {k: str(item.get(k) or "").strip() for k in FIELDS}
        for field in REQUIRED_FIELDS:
            if not row[field]:
                raise ValueError(f"--extra 第 {n} 项（{row['technique_name'] or '未命名'}）缺少 {field}")
        rows.append(row)
    return rows


def merge_extra(rows: list[dict], extras: list[dict]) -> list[dict]:
    """Extras replace a catalog row with the same technique_name (case-insensitive),
    otherwise append."""
    merged = list(rows)
    index = {r["technique_name"].lower(): i for i, r in enumerate(merged)}
    for e in extras:
        key = e["technique_name"].lower()
        if key in index:
            merged[index[key]] = e
        else:
            index[key] = len(merged)
            merged.append(e)
    return merged


def validate_rows(rows: list[dict], source: Path) -> list[str]:
    """Validate required fields, unique names, and detail-file paths."""
    errors: list[str] = []
    seen: dict[str, int] = {}
    base = source.resolve().parent

    if not rows:
        errors.append(f"{source}: 技法库为空")

    for number, row in enumerate(rows, 2):
        for field in REQUIRED_FIELDS:
            if not row.get(field):
                errors.append(f"{source}:{number}: 缺少字段 {field}")

        name = row.get("technique_name", "")
        key = name.casefold()
        if key:
            if key in seen:
                errors.append(f"{source}:{number}: 重复技法 {name}（首次出现于第 {seen[key]} 行）")
            else:
                seen[key] = number

        detail = row.get("detail", "")
        if detail:
            detail_path = (base / detail).resolve()
            if not detail_path.is_relative_to(base) or not detail_path.is_file():
                errors.append(f"{source}:{number}: 找不到详情文件 {detail}")

    return errors


def validate_catalog_pair(file: Path) -> list[str]:
    """Check the shipped Chinese and English catalogs have the same identity order."""
    if file.resolve() != DEFAULT_FILE.resolve():
        return []

    english = DEFAULT_FILE.with_name("brain-methods.en.csv")
    if not english.is_file():
        return [f"找不到英文技法库：{english}"]

    rows = load(DEFAULT_FILE)
    english_rows = load(english)
    errors: list[str] = []
    if len(rows) != len(english_rows):
        errors.append(f"中英文技法库数量不同：{len(rows)} != {len(english_rows)}")

    for number, (row, english_row) in enumerate(zip(rows, english_rows), 2):
        for field in ("category", "technique_name", "good_for", "audience"):
            if row.get(field) != english_row.get(field):
                errors.append(
                    f"中英文技法库第 {number} 行的 {field} 不一致："
                    f"{row.get(field)!r} != {english_row.get(field)!r}"
                )
    return errors


def validate_selector_snapshot(rows: list[dict]) -> list[str]:
    """Check the checked-in selector matches the default catalog renderer."""
    snapshot = DEFAULT_FILE.parent / "brain-selector-zh-cn.html"
    if not snapshot.is_file():
        return [f"找不到离线选择器快照：{snapshot}"]
    if snapshot.read_text(encoding="utf-8") != html_doc(rows):
        return [f"离线选择器快照已过期：{snapshot}，请运行 html --out PATH 更新"]
    return []


def fmt_validation(errors: list[str], as_json: bool) -> str:
    if as_json:
        return json.dumps({"valid": not errors, "errors": errors}, ensure_ascii=False)
    if not errors:
        return "valid：技法库、语言版本和离线选择器均通过校验"
    return "\n".join(f"错误：{error}" for error in errors)


def categories(rows: list[dict]) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    for r in rows:
        counts[r["category"]] = counts.get(r["category"], 0) + 1
    return sorted(counts.items())


def filter_methods(rows: list[dict], args: argparse.Namespace) -> list[dict]:
    wanted = set(args.category or [])
    unknown = wanted - {row["category"].casefold() for row in rows}
    if unknown:
        raise ValueError(f"未知类别：{', '.join(sorted(unknown))}。用 categories 查看类别。")
    if args.good_for is not None:
        goals = {tag for row in rows for tag in row.get("good_for", "").split("|") if tag}
        if not goals:
            raise ValueError("当前技法库没有目标标签，无法使用 --good-for")
        if args.good_for not in goals:
            raise ValueError(f"未知目标：{args.good_for}。可用目标：{', '.join(sorted(goals))}")
    return [
        row for row in rows
        if (not wanted or row["category"].casefold() in wanted)
        and (not args.good_for or args.good_for in row.get("good_for", "").split("|"))
        and (not args.audience or row.get("audience") in (args.audience, "either"))
    ]


def find(rows: list[dict], names: list[str]) -> tuple[list[dict], list[str]]:
    by_name = {r["technique_name"].casefold(): r for r in rows}
    for row in rows:
        if label := row.get("display_name"):
            by_name.setdefault(label.casefold(), row)
    found, missing = [], []
    for n in names:
        r = by_name.get(n.strip().casefold())
        (found if r else missing).append(r if r else n)
    return found, missing


def resolve_detail(row: dict, csv_dir: Path) -> str | None:
    """Return the contents of a row's detail file, or None if there is no detail
    (or the file is missing or outside csv_dir — reported to stderr, not fatal)."""
    if not row.get("detail"):
        return None
    base = csv_dir.resolve()
    path = (base / row["detail"]).resolve()
    if not path.is_relative_to(base):
        print(
            f"# 已拒绝读取技法库目录外的详情文件：{row['technique_name']}: {row['detail']}",
            file=sys.stderr,
        )
        return None
    if not path.is_file():
        print(f"# 找不到技法详情文件：{row['technique_name']}: {row['detail']}", file=sys.stderr)
        return None
    return path.read_text(encoding="utf-8").strip()


def fmt_categories(cats: list[tuple[str, int]], as_json: bool) -> str:
    if as_json:
        return json.dumps([{"category": c, "count": n} for c, n in cats])
    return "\n".join(f"{c}\t{n}" for c, n in cats)


def fmt_list(rows: list[dict], as_json: bool) -> str:
    if as_json:
        return json.dumps(
            [
                {k: r[k] for k in ("category", "technique_name", "display_name", "description")}
                for r in rows
            ],
            ensure_ascii=False,
        )
    return "\n".join(
        f"{r['category']}\t{technique_label(r)}\t{r['description']}"
        for r in rows
    )


def fmt_show(rows: list[dict], csv_dir: Path, as_json: bool) -> str:
    if as_json:
        out = []
        for r in rows:
            d = resolve_detail(r, csv_dir)
            entry = {k: r[k] for k in ("category", "technique_name", "display_name", "description")}
            if d:
                entry["detail"] = d
            out.append(entry)
        return json.dumps(out, ensure_ascii=False)
    blocks = []
    for r in rows:
        block = f"## {technique_label(r)}  [{r['category']}]\n{r['description']}"
        d = resolve_detail(r, csv_dir)
        if d:
            block += f"\n\n{d}"
        blocks.append(block)
    return "\n\n".join(blocks)


CATEGORY_LABELS = {
    "collaborative": "协作发想",
    "creative": "创意联想",
    "deep": "深入探究",
    "introspective_delight": "自我探索",
    "structured": "结构化思考",
    "theatrical": "情境表演",
    "wild": "大胆实验",
    "biomimetic": "自然启发",
    "quantum": "量子类比",
    "cultural": "文化启发",
    "absurdist": "荒诞想象",
    "constraint": "约束激发",
    "speculative_future": "未来推演",
}


def pretty(cat: str) -> str:
    """Turn a category slug (e.g. 'speculative_future') into a display name."""
    return CATEGORY_LABELS.get(cat, cat.replace("_", " ").replace("-", " ").title())


def technique_label(row: dict) -> str:
    """Show a localized label and retain the stable English key when useful."""
    name = row["technique_name"]
    label = row.get("display_name") or name
    return label if label.casefold() == name.casefold() else f"{label} ({name})"


# --- card visuals: a crafted duotone icon + hue per category, plus a per-technique icon ---
# The hues and SVG glyphs are *data*, not logic: they live in the icon sidecar
# (assets/brain-icons.json) so the catalog's visuals can be edited without touching code.
# It maps category slug -> {hue, glyph} and technique name -> svg (inner markup, drawn in
# `currentColor` which the CSS sets to the category hue; the shared CHIP frame is added by
# the renderer). Anything missing falls back here — an unknown category gets a hash-derived
# hue + generic glyph, an unknown/not-yet-iconed technique a neutral mark — so custom
# catalogs always render.

ICON_FILE = DEFAULT_FILE.parent / "brain-icons.json"

CHIP = '<rect x="1.5" y="1.5" width="41" height="41" rx="12" fill="currentColor" fill-opacity="0.12"/>'

_FALLBACK_GLYPH = (
    '<circle cx="22" cy="22" r="11" fill="currentColor" fill-opacity="0.16"/>'
    '<circle cx="22" cy="22" r="11" stroke="currentColor" stroke-width="1.6" fill="none"/>'
    '<circle cx="22" cy="22" r="3.4" fill="currentColor"/>'
)
_FALLBACK_TECH = (
    '<rect x="15" y="15" width="14" height="14" rx="2.5" transform="rotate(45 22 22)" '
    'fill="none" stroke="currentColor" stroke-width="2"/><circle cx="22" cy="22" r="2.4" fill="currentColor"/>'
)


def _load_icons(file: Path = ICON_FILE) -> tuple[dict, dict]:
    """Read the icon sidecar: (category slug -> {hue, glyph}, technique name -> svg).
    A missing or malformed file is non-fatal — everything then uses the fallbacks below."""
    try:
        data = json.loads(file.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return {}, {}
    if not isinstance(data, dict):
        return {}, {}
    return (data.get("categories") or {}), (data.get("techniques") or {})


_CATEGORY_STYLES, _TECH_ICONS = _load_icons()


def _hsl_hex(deg: int, s: float, lt: float) -> str:
    import colorsys

    r, g, b = colorsys.hls_to_rgb((deg % 360) / 360, lt, s)
    return f"#{round(r * 255):02x}{round(g * 255):02x}{round(b * 255):02x}"


def category_style(cat: str) -> tuple[str, str]:
    """(hue, glyph markup) for a category — from the sidecar for the shipped set, derived for extras."""
    style = _CATEGORY_STYLES.get(cat)
    if style and style.get("hue"):
        return style["hue"], style.get("glyph") or _FALLBACK_GLYPH
    deg = int(hashlib.md5(cat.encode("utf-8")).hexdigest(), 16) % 360
    return _hsl_hex(deg, 0.58, 0.52), _FALLBACK_GLYPH


def tech_icon(name: str) -> str:
    """The hand-picked line-icon for a specific technique (neutral mark if unknown)."""
    return _TECH_ICONS.get(name, _FALLBACK_TECH)


SELECTOR_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>头脑风暴技法选择器</title>
<script>
/* set the theme before first paint so there's no light-mode flash */
(function(){ try {
  var t = localStorage.getItem('brainstorming-theme');
  if (!t) { t = (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light'; }
  document.documentElement.setAttribute('data-theme', t);
} catch(e){} })();
</script>
<style>
  :root {
    --bg:#f6f7fb; --surface:#fff; --ink:#1c1e2b; --muted:#6b7080;
    --accent:#5b4bdc; --accent-ink:#5b4bdc; --warn:#c0561f;
    --line:#e6e8f0; --control:#eef0f7; --control2:#f1f2f8; --raised:#fff;
    --cnt:#b9bdce; --foot:#aeb2c4; --shadow:rgba(20,20,50,.06);
  }
  :root[data-theme="dark"] {
    --bg:#0f1117; --surface:#171a23; --ink:#e7e9f2; --muted:#9aa0b4;
    --accent:#6d5cf0; --accent-ink:#a99bff; --warn:#e08a4a;
    --line:#2a2f3e; --control:#222634; --control2:#1d212d; --raised:#2c3242;
    --cnt:#5a6076; --foot:#5a6076; --shadow:rgba(0,0,0,.45);
  }
  /* lift the category hue toward white on dark surfaces so deep hues stay legible */
  :root[data-theme="dark"] section > h2 { color:color-mix(in srgb, var(--c) 62%, #fff); }
  :root[data-theme="dark"] .tech .ico { color:color-mix(in srgb, var(--c) 68%, #fff); }
  :root[data-theme="dark"] label.tech:has(input:checked) { border-color:color-mix(in srgb, var(--c) 60%, #fff); }
  .titlerow { display:flex; align-items:flex-start; justify-content:space-between; gap:12px; }
  .themebtn { flex:none; width:36px; height:36px; border-radius:9px; background:var(--control); color:var(--ink); font-size:17px; line-height:1; display:inline-flex; align-items:center; justify-content:center; }
  .themebtn:hover { background:var(--raised); }
  * { box-sizing:border-box; }
  body { margin:0; font:16px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; background:var(--bg); color:var(--ink); }
  header { position:sticky; top:0; z-index:5; background:var(--surface); padding:20px 0 12px; border-bottom:1px solid var(--line); box-shadow:0 2px 12px var(--shadow); }
  .hwrap { max-width:1120px; margin:0 auto; padding:0 24px; }  /* align header content with the card column on wide screens */
  h1 { margin:0 0 4px; font-size:24px; letter-spacing:-.02em; }
  .sub { margin:0 0 12px; color:var(--muted); font-size:14px; max-width:74ch; }
  button { font:inherit; border:0; border-radius:8px; cursor:pointer; }
  .composer { display:flex; flex-direction:column; gap:9px; margin:6px 0 12px; }
  .grp { display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
  .glabel { font-size:11px; text-transform:uppercase; letter-spacing:.07em; color:var(--muted); min-width:74px; }
  .modes { display:inline-flex; background:var(--control); border-radius:9px; padding:3px; gap:2px; }
  .mode { padding:7px 13px; font-size:14px; font-weight:600; color:var(--muted); background:transparent; }
  .mode.on { background:var(--raised); color:var(--accent-ink); box-shadow:0 1px 3px var(--shadow); }
  .modehint { flex:1 1 240px; min-width:0; font-size:13px; color:var(--muted); font-style:italic; }
  .pill { font-size:13px; color:var(--muted); background:var(--control); padding:6px 12px; border-radius:20px; }
  .pill b { color:var(--accent-ink); }
  .step { display:inline-flex; align-items:center; gap:7px; font-size:13px; color:var(--ink); background:var(--control2); padding:4px 6px 4px 12px; border-radius:20px; }
  .step b { min-width:12px; text-align:center; font-size:14px; color:var(--ink); }
  .step button { width:24px; height:24px; border-radius:50%; background:var(--raised); color:var(--muted); font-size:17px; line-height:22px; text-align:center; box-shadow:0 1px 2px var(--shadow); }
  .step button:hover { color:var(--accent-ink); }
  .total { font-size:12px; color:var(--muted); }
  .total.warn { color:var(--warn); font-weight:600; }
  .bar { display:flex; gap:10px 14px; align-items:center; flex-wrap:wrap; }
  #copy { margin-left:auto; padding:9px 22px; background:var(--accent); color:#fff; font-size:14px; font-weight:700; }
  #copy:hover { filter:brightness(1.07); }
  .chips { flex:1 1 320px; min-width:0; display:flex; gap:7px; flex-wrap:wrap; align-items:center; }
  .chip { font-size:12px; padding:4px 11px; border-radius:16px; border:0; color:#fff; background:var(--cc); font-weight:600; cursor:pointer; }
  .chip:hover { filter:brightness(1.08); }
  .banner { max-height:0; overflow:hidden; transition:max-height .25s ease, padding .22s ease, margin .22s ease; background:linear-gradient(90deg,var(--accent),#8275f2); color:#fff; border-radius:10px; font-weight:700; text-align:center; padding:0 14px; }
  .banner.show { max-height:64px; padding:13px 14px; margin-top:10px; }
  .banner.fail { background:linear-gradient(90deg,var(--warn),#e0894a); }
  main { padding:18px 24px 60px; max-width:1120px; margin:0 auto; }
  section { margin:0 0 26px; }
  section > h2 { font-size:13px; text-transform:uppercase; letter-spacing:.08em; color:var(--c); margin:0 0 10px; border-bottom:1px solid color-mix(in srgb, var(--c) 24%, var(--line)); padding-bottom:6px; }
  section > h2 .cnt { color:color-mix(in srgb, var(--c) 45%, var(--cnt)); margin-left:6px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(min(100%,360px),1fr)); gap:10px; }
  label.tech { display:flex; gap:12px; align-items:flex-start; background:color-mix(in srgb, var(--c) 5%, var(--surface)); border:1px solid color-mix(in srgb, var(--c) 18%, var(--line)); border-radius:10px; padding:11px 13px; cursor:pointer; transition:border-color .12s, box-shadow .12s, background .12s; }
  label.tech:hover { border-color:color-mix(in srgb, var(--c) 45%, var(--surface)); }
  label.tech input { margin-top:2px; width:17px; height:17px; accent-color:var(--c); flex:none; }
  label.tech:has(input:checked) { border-color:var(--c); background:color-mix(in srgb, var(--c) 12%, var(--surface)); box-shadow:0 0 0 2px color-mix(in srgb, var(--c) 30%, transparent); }
  .tech .ic2 { display:flex; gap:5px; flex:none; }
  .tech .ico { width:40px; height:40px; flex:none; color:var(--c); }
  .tech .n { font-weight:600; display:block; }
  .tech .d { color:var(--muted); font-size:13.5px; display:block; margin-top:2px; }
  .tech .gf { color:var(--accent-ink); font-size:11px; display:block; margin-top:5px; opacity:.85; }
  .grouphdr { margin:30px 0 12px; font-size:12px; text-transform:uppercase; letter-spacing:.14em; font-weight:700; color:var(--c); opacity:.92; border-bottom:1px solid color-mix(in srgb, var(--c) 22%, var(--line)); padding-bottom:7px; }
  main > .grouphdr:first-child { margin-top:2px; }
  :root[data-theme="dark"] .grouphdr { color:color-mix(in srgb, var(--c) 62%, #fff); }
  .goals { display:flex; gap:7px; flex-wrap:wrap; }
  .goal { font-size:12px; padding:5px 12px; border-radius:16px; background:var(--control); color:var(--muted); font-weight:600; }
  .goal:hover { color:var(--ink); }
  .goal.on { background:var(--accent); color:#fff; }
  label.tech.invent { border-style:dashed; background:transparent; }
  label.tech.invent:hover { border-color:var(--c); }
  label.tech.invent .n { color:var(--c); }
  label.tech.hidden { display:none; }
  @media (max-width:700px), (max-height:560px) {
    header { position:static; }
    .hwrap, main { padding-inline:14px; }
    .tech .ico { width:28px; height:28px; }
  }
  footer { text-align:center; color:var(--foot); font-size:12px; padding:24px; }
</style>
</head>
<body>
<header>
  <div class="hwrap">
  <div class="titlerow">
    <h1>头脑风暴技法选择器</h1>
    <button id="theme" class="themebtn" type="button" aria-label="切换明暗主题" title="切换明暗主题"></button>
  </div>
  <p class="sub">选好模式后，点击<strong>复制提示</strong>，粘贴到对话中并补充主题。{{TOTAL}}</p>

  <div class="composer">
    <div class="grp">
      <span class="glabel">协作模式</span>
      <div class="modes" id="modes">
        <button type="button" class="mode on" data-mode="facilitator">主持</button>
        <button type="button" class="mode" data-mode="partner">共创</button>
        <button type="button" class="mode" data-mode="autonomous">代想</button>
      </div>
      <span class="modehint" id="modehint"></span>
    </div>
    <div class="grp">
      <span class="glabel">技法</span>
      <span class="pill">已选 <b id="pickN">0</b><span id="hiddenPicks"></span></span>
      <span class="step">随机抽取 <button type="button" data-step="rand" data-d="-1">&minus;</button><b id="randN">0</b><button type="button" data-step="rand" data-d="1">+</button></span>
      <span class="step">现场发明 <button type="button" data-step="inv" data-d="-1">&minus;</button><b id="invN">0</b><button type="button" data-step="inv" data-d="1">+</button></span>
      <span class="step">由助手挑选 <button type="button" data-step="ai" data-d="-1">&minus;</button><b id="aiN">0</b><button type="button" data-step="ai" data-d="1">+</button></span>
      <span class="total" id="total">共 0 种 · 可直接开始</span>
      <button id="copy" type="button">复制提示</button>
    </div>
  </div>

  {{GOALBAR}}
  <div class="bar">
    <span class="glabel">跳至类别</span>
    <div class="chips" id="chips">{{CHIPS}}</div>
  </div>

  <div class="banner" id="banner">&#10003; 已复制，粘贴回对话即可开始。</div>
  </div>
</header>
<main>
{{BODY}}
</main>
<footer>头脑风暴 · 技法选择</footer>
<script>
(function(){
  var $ = function(id){ return document.getElementById(id); };
  var all = Array.prototype.slice;
  var boxes = all.call(document.querySelectorAll('input[type=checkbox]'));
  var techBoxes = boxes.filter(function(b){ return b.dataset.name; });      // real technique cards
  var inventBoxes = boxes.filter(function(b){ return b.dataset.invent; });  // per-category "invent in the spirit of" cards
  var header = document.querySelector('header');
  var sections = all.call(document.querySelectorAll('section'));
  var state = { mode: 'facilitator', rand: 0, inv: 0, ai: 0 };
  var MODE_HINTS = {
    'facilitator': '你负责发想，助手用提问和约束引导你。',
    'partner': '你提出想法，助手补充建议，并区分双方的想法。',
    'autonomous': '助手完成发想并展示结果，你可以接着讨论。'
  };
  var MODE_LABELS = { facilitator: '主持', partner: '共创', autonomous: '代想' };
  function setHint(){ $('modehint').textContent = MODE_HINTS[state.mode] || ''; }

  var themeBtn = $('theme');
  function setThemeIcon(){ themeBtn.textContent = document.documentElement.getAttribute('data-theme') === 'dark' ? '☀' : '☾'; }
  themeBtn.addEventListener('click', function(){
    var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    try { localStorage.setItem('brainstorming-theme', next); } catch(e){}
    setThemeIcon();
  });

  all.call(document.querySelectorAll('.mode')).forEach(function(b){
    b.addEventListener('click', function(){
      all.call(document.querySelectorAll('.mode')).forEach(function(m){ m.classList.remove('on'); });
      b.classList.add('on');
      state.mode = b.dataset.mode;
      setHint();
    });
  });

  all.call(document.querySelectorAll('[data-step]')).forEach(function(btn){
    btn.addEventListener('click', function(){
      var k = btn.dataset.step, d = parseInt(btn.dataset.d, 10);
      state[k] = Math.max(0, state[k] + d);
      update();
    });
  });

  // Category chips are jump-nav: click one to smooth-scroll its section into view,
  // offsetting by the sticky header's height so the heading isn't hidden beneath it.
  all.call(document.querySelectorAll('.chip')).forEach(function(chip){
    chip.addEventListener('click', function(){
      var sec = null;
      for (var i = 0; i < sections.length; i++){ if (sections[i].dataset.cat === chip.dataset.cat){ sec = sections[i]; break; } }
      if (!sec){ return; }
      var offset = getComputedStyle(header).position === 'sticky' ? header.offsetHeight : 0;
      var top = sec.getBoundingClientRect().top + window.pageYOffset - offset - 8;
      window.scrollTo({ top: top, behavior: 'smooth' });
    });
  });

  boxes.forEach(function(b){
    b.addEventListener('change', function(){
      if (b.dataset.name){
        techBoxes.forEach(function(copy){
          if (copy.dataset.name === b.dataset.name){ copy.checked = b.checked; }
        });
      }
      update();
    });
  });

  // Count only the home card for techniques also shown in the classic group.
  function checkedTech(){
    return techBoxes.filter(function(b){ return b.checked && !b.dataset.lead; });
  }
  function checkedInvent(){ return inventBoxes.filter(function(b){ return b.checked; }); }

  function update(){
    // rand can't exceed what the pool can supply — keep the counter honest with the draw
    state.rand = Math.min(state.rand, randomPool().length);
    var picks = checkedTech();
    var hidden = picks.filter(function(b){ return b.closest('.hidden'); }).length;
    $('pickN').textContent = picks.length;
    $('hiddenPicks').textContent = hidden ? '（含筛选外 ' + hidden + ' 种）' : '';
    $('randN').textContent = state.rand;
    $('invN').textContent = state.inv;
    $('aiN').textContent = state.ai;
    var total = picks.length + state.rand + state.inv + checkedInvent().length + state.ai;
    var t = $('total');
    t.textContent = '共 ' + total + ' 种' + (total ? '' : ' · 可直接开始');
    t.classList.toggle('warn', total > 5);
  }

  // "Great for" goal filter: clicking a goal narrows visible cards to those tagged with it.
  var goalBtns = all.call(document.querySelectorAll('.goal'));
  function activeGoals(){ return goalBtns.filter(function(b){ return b.classList.contains('on'); }); }
  function applyFilter(){
    var act = activeGoals();
    techBoxes.forEach(function(inp){
      var good = (inp.dataset.good || '').split('|');
      var show = !act.length || act.some(function(btn){ return good.includes(btn.dataset.goal); });
      inp.closest('label').classList.toggle('hidden', !show);
    });
    update();
  }
  goalBtns.forEach(function(b){ b.addEventListener('click', function(){ b.classList.toggle('on'); applyFilter(); }); });

  function randomPool(){
    return techBoxes.filter(function(b){ return !b.checked && !b.dataset.lead && !b.closest('.hidden'); });
  }

  function sample(arr, n){
    var a = arr.slice(), out = [];
    while (out.length < n && a.length){ out.push(a.splice(Math.floor(Math.random() * a.length), 1)[0]); }
    return out;
  }

  function compose(){
    var picks = checkedTech().map(function(b){ return { n: b.dataset.name, label: b.dataset.label, c: b.dataset.cat, key: b.dataset.category, d: b.dataset.desc, r: false }; });
    var rnd = sample(randomPool(), state.rand).map(function(b){ return { n: b.dataset.name, label: b.dataset.label, c: b.dataset.cat, key: b.dataset.category, d: b.dataset.desc, r: true }; });
    var techs = picks.concat(rnd);
    var L = ['使用 $brainstorm 开始这一轮。', '', '协作模式：' + MODE_LABELS[state.mode] + ' (' + state.mode + ')'];
    var goals = activeGoals().map(function(btn){ return btn.textContent; });
    if (goals.length){ L.push('探索目标：' + goals.join('、')); }
    if (techs.length){
      L.push('', '采用的技法：');
      techs.forEach(function(t, i){
        var name = t.label === t.n ? t.n : t.label + ' (' + t.n + ')';
        L.push((i + 1) + '. ' + (t.r ? '【随机】' : '') + name + ' · ' + t.c + ' [' + t.key + ']');
        L.push('   ' + t.d);
      });
    }
    var extra = [];
    if (state.inv > 0){ extra.push('现场发明 ' + state.inv + ' 种新技法 (invent ' + state.inv + ')'); }
    checkedInvent().forEach(function(b){ extra.push('沿着「' + b.dataset.invent + '」类别发明一种技法 (invent 1)'); });
    if (state.ai > 0){ extra.push('按目标再挑选 ' + state.ai + ' 种技法 (you choose ' + state.ai + ')'); }
    if (extra.length){ L.push('', '额外安排：', ...extra.map(function(line){ return '- ' + line; })); }
    if (!techs.length && !extra.length){
      L.push("", state.mode === 'autonomous'
        ? '请自行挑选技法、展开探索，再展示结果。'
        : '先对齐主题和目标，再按需要推荐一种或少量合适的技法。');
    }
    return L.join('\n');
  }

  function fallbackCopy(t){
    var ta = document.createElement('textarea');
    ta.value = t; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.focus(); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch(e){ ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  function flash(ok, text){
    var b = $('banner');
    b.classList.toggle('fail', !ok);
    b.innerHTML = ok
      ? '✓ 已复制，粘贴回对话即可开始。'
      : '⚠ 无法访问剪贴板。请复制弹窗里的文本，再粘贴回对话。';
    b.classList.add('show');
    setTimeout(function(){ b.classList.remove('show'); }, 4500);
    // Last resort on a hard failure: a prefilled, selectable prompt so the text is never lost.
    if (!ok){ window.prompt('请复制下方文本，再粘贴回对话：', text); }
  }

  $('copy').addEventListener('click', function(){
    var text = compose();
    if (navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(
        function(){ flash(true, text); },
        function(){ flash(fallbackCopy(text), text); }
      );
    } else { flash(fallbackCopy(text), text); }
  });

  setHint();
  setThemeIcon();
  update();
})();
</script>
</body>
</html>
"""


# --- browse-page layout: a "Proven & Professional" lead group, then super-groups ----------
CLASSIC_GROUP = "经典技法"
LEAD_HUE = "#3d4f73"  # a dignified slate for the professional lead group

# Super-group order for the shipped categories. Categories not listed (e.g. user-added
# via --extra) render last under "More", alphabetically — so custom catalogs always show.
CATEGORY_GROUPS = (
    ("结构化与分析", ("structured", "deep")),
    ("创意与联想", ("creative", "biomimetic", "cultural", "speculative_future", "quantum")),
    ("打破常规", ("wild", "absurdist", "theatrical", "constraint")),
    ("反思与协作", ("introspective_delight", "collaborative")),
)

# Human labels for the `good_for` goal tags; this dict's order is the filter-bar order.
GOAL_LABELS = {
    "feature": "设计功能",
    "novel": "探索新概念",
    "strategy": "制定策略",
    "planning": "规划",
    "diagnosis": "诊断问题",
    "personal": "个人与生活",
    "unstuck": "突破卡点",
}


def _good_for_label(good: str) -> str:
    parts = [GOAL_LABELS.get(g, g) for g in good.split("|") if g]
    return ("适用：" + " · ".join(parts)) if parts else ""


def _svg(inner: str) -> str:
    return f'<svg class="ico" viewBox="0 0 44 44" xmlns="http://www.w3.org/2000/svg">{CHIP}{inner}</svg>'


def _card(r: dict, lead: bool = False) -> str:
    """One technique card. `lead=True` cards live in the cross-cutting professional group;
    they carry their own category hue (inline --c) and data-lead so selection can de-dupe."""
    name = html.escape(r["technique_name"])
    label = html.escape(r.get("display_name") or r["technique_name"])
    category = html.escape(r["category"])
    desc = html.escape(r["description"])
    hue, glyph = category_style(r["category"])
    disp_cat = html.escape(pretty(r["category"]))
    good = html.escape(r.get("good_for", ""))
    prov = html.escape(r.get("provenance", ""))
    style = f' style="--c:{hue}"' if lead else ""
    lead_attr = ' data-lead="1"' if lead else ""
    gf = _good_for_label(r.get("good_for", ""))
    gf_html = f'<span class="gf">{html.escape(gf)}</span>' if gf else ""
    return (
        f'<label class="tech"{style}><input type="checkbox" '
        f'data-name="{name}" data-label="{label}" data-category="{category}" data-cat="{disp_cat}" data-desc="{desc}" data-good="{good}" data-prov="{prov}"{lead_attr}>'
        f'<span class="ic2">{_svg(glyph)}{_svg(tech_icon(r["technique_name"]))}</span>'
        f'<span><span class="n">{label}</span><span class="d">{desc}</span>{gf_html}</span></label>'
    )


def _invent_card(disp_cat: str, glyph: str) -> str:
    """A dashed 'invent on the fly, in this category's spirit' card appended to each section."""
    return (
        f'<label class="tech invent"><input type="checkbox" data-invent="{disp_cat}">'
        f'<span class="ic2">{_svg(glyph)}</span>'
        f'<span><span class="n">为「{disp_cat}」发明技法</span>'
        f'<span class="d">现场设计一种符合「{disp_cat}」类别特点的新技法。</span></span></label>'
    )


def html_doc(rows: list[dict]) -> str:
    """Render the self-contained 'browse all techniques' selection page from the catalog.

    Deterministic ordering so the shipped asset can be snapshot-tested against the CSV:
    a cross-cutting "Proven & Professional" lead group (every `classic`-tagged row), then
    the categories in fixed super-group order, then any unlisted/custom categories under
    "More" alphabetically. Techniques render in file order within a category. A `classic`
    row appears both in the lead group and its home category; the page de-dupes on select.
    """
    groups: dict[str, list[dict]] = {}
    for r in rows:
        groups.setdefault(r["category"], []).append(r)

    body: list[str] = []
    chips: list[str] = []

    def add_section(cat: str) -> None:
        hue, glyph = category_style(cat)
        disp = html.escape(pretty(cat))
        cards = [_card(r) for r in groups[cat]]
        cards.append(_invent_card(disp, glyph))
        chips.append(f'<button type="button" class="chip" data-cat="{disp}" style="--cc:{hue}">{disp}</button>')
        body.append(
            f'<section data-cat="{disp}" style="--c:{hue}"><h2>{disp}<span class="cnt">{len(groups[cat])}</span></h2>'
            f'<div class="grid">{"".join(cards)}</div></section>'
        )

    # 1) lead group — every classic-tagged technique, cross-category (no invent card here)
    classics = [r for r in rows if r.get("provenance", "").lower() == "classic"]
    if classics:
        disp = html.escape(CLASSIC_GROUP)
        lead_cards = "".join(_card(r, lead=True) for r in classics)
        chips.append(f'<button type="button" class="chip" data-cat="{disp}" style="--cc:{LEAD_HUE}">{disp}</button>')
        body.append(
            f'<section data-cat="{disp}" style="--c:{LEAD_HUE}"><h2>{disp}<span class="cnt">{len(classics)}</span></h2>'
            f'<div class="grid">{lead_cards}</div></section>'
        )

    # 2) shipped categories, in super-group order
    placed = set()
    for group_title, cats in CATEGORY_GROUPS:
        present = [c for c in cats if c in groups]
        if not present:
            continue
        hue, _ = category_style(present[0])
        body.append(f'<h2 class="grouphdr" style="--c:{hue}">{html.escape(group_title)}</h2>')
        for c in present:
            add_section(c)
            placed.add(c)

    # 3) leftover (custom / --extra) categories, alphabetically
    leftover = sorted(c for c in groups if c not in placed)
    if leftover:
        body.append('<h2 class="grouphdr" style="--c:#8a8f9e">其他类别</h2>')
        for c in leftover:
            add_section(c)

    # goal-affinity filter bar — only if the catalog actually carries good_for tags
    present_goals: set[str] = set()
    for r in rows:
        for g in (r.get("good_for", "") or "").split("|"):
            if g:
                present_goals.add(g)
    goalbar = ""
    if present_goals:
        ordered = [g for g in GOAL_LABELS if g in present_goals] + sorted(present_goals - set(GOAL_LABELS))
        gchips = "".join(
            f'<button type="button" class="goal" data-goal="{html.escape(g)}">{html.escape(GOAL_LABELS.get(g, g))}</button>'
            for g in ordered
        )
        goalbar = (
            f'<div class="bar"><span class="glabel">按目标筛选</span><div class="goals" id="goals">{gchips}</div></div>'
        )

    total = html.escape(f"共 {len(groups)} 个类别，{len(rows)} 种技法。")
    slots = {
        "{{BODY}}": "\n".join(body),
        "{{CHIPS}}": "".join(chips),
        "{{GOALBAR}}": goalbar,
        "{{TOTAL}}": total,
    }
    return re.sub(r"\{\{(?:BODY|CHIPS|GOALBAR|TOTAL)\}\}", lambda m: slots[m.group(0)], SELECTOR_TEMPLATE)


def pin_utf8(stream):
    """Pin a console stream to UTF-8, keeping its own error handler.

    `--extra` technique text and the technique names echoed to stderr are
    arbitrary user input, so either stream can carry a character the platform
    default cannot encode (cp1252 on Windows) and print() then raises.

    errors= is passed through deliberately: reconfigure(encoding=...) alone
    resets the handler to "strict", which would silently downgrade stderr's
    POSIX default of "backslashreplace" and turn a diagnostic about an
    undecodable path into a traceback.
    """
    reconfigure = getattr(stream, "reconfigure", None)
    if reconfigure is not None:
        reconfigure(encoding="utf-8", errors=getattr(stream, "errors", None) or "strict")


def main(argv: list[str] | None = None) -> int:
    pin_utf8(sys.stdout)
    pin_utf8(sys.stderr)
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument(
        "--file", type=Path, default=DEFAULT_FILE, help="技法 CSV，默认使用 assets/brain-methods.csv"
    )
    p.add_argument(
        "--extra",
        type=Path,
        help="额外技法的 JSON 文件，合并到所有子命令中",
    )
    p.add_argument("--json", action="store_true", help="输出结构化 JSON")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("categories", help="列出类别及技法数量")
    pl = sub.add_parser("list", help="按条件筛选技法，或用 --all 列出全部")
    pl.add_argument("--all", action="store_true", help="列出完整技法库")
    ps = sub.add_parser("show", help="查看指定技法的说明和详情")
    ps.add_argument("names", nargs="+")
    pr = sub.add_parser("random", help="随机抽取技法")
    for parser in (pl, pr):
        parser.add_argument("--category", action="append", type=str.casefold, help="指定类别，可重复使用")
        parser.add_argument("--good-for", help="指定一个目标，如 diagnosis 或 feature")
        parser.add_argument("--audience", choices=("solo", "group", "either"),
                            help="solo 单人，group 多人，两者均包含通用技法。either 仅选通用技法")
    pr.add_argument("-n", type=int, default=1, help="抽取数量，必须是正整数，默认 1")
    sub.add_parser("validate", help="验证技法库和离线选择器快照")
    ph = sub.add_parser("html", help="生成可离线使用的技法选择器")
    ph.add_argument("--out", help="选择器的输出文件路径")
    args = p.parse_args(argv)

    if not args.file.is_file():
        print(f"错误：找不到技法库：{args.file}", file=sys.stderr)
        return 2
    rows = load(args.file)
    if args.extra:
        if not args.extra.is_file():
            print(f"错误：找不到 --extra 文件：{args.extra}", file=sys.stderr)
            return 2
        try:
            rows = merge_extra(rows, load_extra(args.extra))
        except (OSError, ValueError) as e:
            print(f"错误：无法读取 --extra：{e}", file=sys.stderr)
            return 2
    csv_dir = args.file.resolve().parent

    if args.cmd == "categories":
        print(fmt_categories(categories(rows), args.json))
    elif args.cmd in ("list", "random"):
        if args.cmd == "list" and not (args.all or args.category or args.good_for or args.audience):
            pl.error("请指定筛选条件，或用 --all 列出全部技法")
        if args.cmd == "random" and args.n < 1:
            pr.error("-n 必须是正整数")
        try:
            pool = filter_methods(rows, args)
        except ValueError as error:
            p.error(str(error))
        if not pool:
            print("# 没有匹配的技法", file=sys.stderr)
            return 1
        if args.cmd == "random":
            pool = random.sample(pool, min(args.n, len(pool)))
        print(fmt_list(pool, args.json))
    elif args.cmd == "show":
        found, missing = find(rows, args.names)
        for m in missing:
            print(f"# 找不到技法：{m}", file=sys.stderr)
        if not found:
            return 1
        print(fmt_show(found, csv_dir, args.json))
    elif args.cmd == "validate":
        errors = validate_rows(rows, args.file)
        if not args.extra:
            errors.extend(validate_catalog_pair(args.file))
            if args.file.resolve() == DEFAULT_FILE.resolve():
                errors.extend(validate_selector_snapshot(rows))
        print(fmt_validation(errors, args.json))
        return 1 if errors else 0
    elif args.cmd == "html":
        if not args.out:
            print(
                "错误：html 需要 --out PATH，将选择器写入指定文件。",

                file=sys.stderr,
            )
            return 2
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html_doc(rows), encoding="utf-8", newline="\n")
        print(f"已写入 {out}（{len(categories(rows))} 个类别，{len(rows)} 种技法）")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        # Piped output on Windows defaults to a legacy code page, not UTF-8.
        pin_utf8(sys.stdout)
        pin_utf8(sys.stderr)
    sys.exit(main())
