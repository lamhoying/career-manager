#!/usr/bin/env python3
"""PDF **版式几何探针**（v2.41.2 新增）—— 出包后的「零内容」检查器。

**为什么需要它**：投递件 PDF 含真实 PII（姓名 / 电话 / 邮箱 / 照片）。此前出包后的
目检方式是「把 PDF 页面渲染成 PNG 再交给视觉模型看」，这等于把真实身份信息送进推理侧
（两次事故复盘：姓名被复述 1 次、多张含照片的页面被读取）。
**版式问题绝大多数是几何问题** —— 页数 / 留白 / 对齐 / 折行 / 越界 / 头部行结构，
全部可以用 bbox 坐标算出来，**完全不需要看像素，更不需要看正文**。

**与 `check_pdf_kinsoku.py` 的分工**
- 本脚本：**结构层**（页数、留白、行分组、越界、头部行结构）—— 零文字、零图像
- `check_pdf_kinsoku.py`：**断行层**（行首标点）—— 只报坐标，原文须 `--show-text`
- **观感层**（美观 / 视觉重心 / 颜色协调）：只能看图 ⇒ 必须走 `--identity none`
  匿名渲染到 `/tmp`，看完即删；**禁止**对含真值的 PDF/DOCX/HTML 直接看图

判据
----
1. **越界**：任一文字块超出页边 0.5cm ⇒ 报（= 裁字 / 溢出）
2. **末页留白**：> 8cm ⇒ 提示「末页偏空」（不阻断，供「补内容 / 压页」决策）
3. **头部行结构**：首页前 N 行逐行给出「块数 + x 区间 + y」⇒ 可直接看出是否折行、
   是否左右两列对齐（正常形态：第 1 行 1 块且 x 跨到右侧，其后 3 行各 1 块右端齐）
4. **折行**：同一逻辑行被拆成多块且 y 差 ≤ 4pt ⇒ 计入同行（容差可调）

依赖：`pymupdf`（本脚本**不进** `validate_career_dna.py` 闸门链 —— 闸门须在
`python3 -S -E` 下以纯标准库运行；本探针是**独立的出包后检查**）。

用法
----
    python3 check_pdf_layout.py <pdf> [<pdf> ...] [--rows N] [--json]
      --rows N   首页展示头部前 N 行（默认 5）
      --json     机器可读输出（便于与其他探针串联）
退出码：0 = 无越界；1 = 有越界块；2 = 参数缺失 / 依赖缺失。
"""
import json
import sys

try:
    import pymupdf
except ImportError:                                  # pragma: no cover
    sys.stderr.write("需要 pymupdf：pip install pymupdf\n")
    sys.exit(2)

CM = 28.3464567        # 1cm = 28.3465pt
ROW_TOL = 4.0          # 同行判定容差（pt）
EDGE_TOL = 0.5         # 越界阈值（cm）
EMPTY_TAIL_CM = 8.0    # 末页「偏空」提示阈值（cm）


def _group_rows(blocks):
    """按 y0 聚类成「视觉行」→ [[block, ...], ...]（每行内按 x0 排序）。"""
    rows, cur = [], []
    for b in sorted(blocks, key=lambda b: (round(b[1], 1), b[0])):
        if not cur or abs(b[1] - cur[0][1]) <= ROW_TOL:
            cur.append(b)
        else:
            rows.append(cur)
            cur = [b]
    if cur:
        rows.append(cur)
    return [sorted(r, key=lambda b: b[0]) for r in rows]


def probe(path):
    doc = pymupdf.open(path)
    out = {"file": path, "pages": len(doc), "items": []}
    for pno, page in enumerate(doc, 1):
        W, H = page.rect.width, page.rect.height
        blocks = [b for b in page.get_text("blocks") if b[4].strip()]
        rows = _group_rows(blocks)
        if blocks:
            x0 = min(b[0] for b in blocks)
            x1 = max(b[2] for b in blocks)
            y0 = min(b[1] for b in blocks)
            y1 = max(b[3] for b in blocks)
        else:
            x0 = y0 = x1 = y1 = 0.0
        over = [b for b in blocks
                if b[0] < EDGE_TOL * CM or b[1] < EDGE_TOL * CM
                or b[2] > W - EDGE_TOL * CM or b[3] > H - EDGE_TOL * CM]
        out["items"].append({
            "page": pno, "w_cm": round(W / CM, 2), "h_cm": round(H / CM, 2),
            "blocks": len(blocks), "rows": len(rows),
            "images": len(page.get_images(full=True)),
            "pad_l": round(x0 / CM, 2), "pad_r": round((W - x1) / CM, 2),
            "pad_t": round(y0 / CM, 2), "pad_b": round((H - y1) / CM, 2),
            "fill_pct": round((y1 - y0) / H * 100, 1) if blocks else 0.0,
            "overflow": len(over),
            "head_rows": [
                {"n": i + 1, "blocks": len(r),
                 "x": [round(min(b[0] for b in r) / CM, 2),
                       round(max(b[2] for b in r) / CM, 2)],
                 "y": round(r[0][1] / CM, 2)}
                for i, r in enumerate(rows)
            ],
        })
    doc.close()
    return out


def report(res, head_rows=5):
    print(f"===== {res['file']} | 页数={res['pages']}")
    for it in res["items"]:
        print(f"  p{it['page']}: 块={it['blocks']} 行={it['rows']} 图={it['images']} | "
              f"左={it['pad_l']:.2f} 右={it['pad_r']:.2f} "
              f"上={it['pad_t']:.2f} 下={it['pad_b']:.2f} cm | "
              f"内容占比={it['fill_pct']:.1f}% | 越界块={it['overflow']}")
        if it["page"] == 1 and it["head_rows"]:
            print("    头部行结构（块数 / x 区间 cm / y cm）：")
            for hr in it["head_rows"][:head_rows]:
                print(f"      行{hr['n']}: 块={hr['blocks']} "
                      f"x={hr['x'][0]:.2f}~{hr['x'][1]:.2f} y={hr['y']:.2f}")
    last = res["items"][-1] if res["items"] else None
    if last:
        pct = last["pad_b"] / last["h_cm"] * 100 if last["h_cm"] else 0
        flag = " ⚠️ 末页偏空（>8cm）" if last["pad_b"] > EMPTY_TAIL_CM else ""
        print(f"  末页底部留白={last['pad_b']:.2f}cm（{pct:.0f}%）{flag}")
    bad = sum(it["overflow"] for it in res["items"])
    print(f"  越界合计={bad}")
    return bad


def main(argv):
    args = argv[1:]
    if not args:
        sys.stderr.write(__doc__)
        return 2
    as_json = "--json" in args
    rows = 5
    if "--rows" in args:
        try:
            rows = int(args[args.index("--rows") + 1])
        except (IndexError, ValueError):
            sys.stderr.write("--rows 需要一个整数\n")
            return 2
    skip = {"--json", "--rows"}
    paths, i = [], 0
    while i < len(args):
        a = args[i]
        if a in skip:
            i += 2 if a == "--rows" else 1
            continue
        if a.startswith("-"):
            i += 1
            continue
        paths.append(a)
        i += 1
    if not paths:
        sys.stderr.write(__doc__)
        return 2

    total_bad = 0
    if as_json:
        payload = []
        for p in paths:
            res = probe(p)
            payload.append(res)
            total_bad += sum(it["overflow"] for it in res["items"])
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        for p in paths:
            total_bad += report(probe(p), head_rows=rows)
        print(f"\n越界合计 {total_bad} 处")
        print("（本探针不读取正文、不生成图像 —— 观感目检须走 --identity none 匿名渲染）")
    return 1 if total_bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
