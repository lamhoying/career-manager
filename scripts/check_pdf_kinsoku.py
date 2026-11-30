#!/usr/bin/env python3
"""PDF **行首标点**探针（v2.24.0）—— 出包后的版式检漏器。

**为什么需要它**：`reportlab` 对 CJK **逐字符断行、无禁则 / 避头尾** ⇒ 标点可能落到行首
（「，」「：」等）。**机制级修复经实测不可行**：`U+2060`（word joiner）/ `U+00A0`（nbsp）
**均无法抑制断行** —— 分页法正样本实测（每变体独占一页）：原样在 N=47 触发行首 `，`；
加 `U+2060` 后仍 N=46 触发 ⇒ 只能走「**文本层规避（改词序）+ 本探针检漏**」。

**性质**：**只读检漏 · 不改文件**。按 ，它是**每份投递件出 PDF 后的一步**（治标手段
必须每包重做，机制不承载）。

判据
----
逐行取**首个非空白字符**，命中禁则标点集即报。**必须排除两类已知假阳性**（v2.24.0 实测）：
  ① **平铺水印**被 PDF 文本层按 block 切开，右半段以 `]` 起头（含「仅供招聘评估使用」）；
  ② **目录引导线**（`. . . .` 点号串，**可带页码尾**，如 `. . . 2`）。
另：`·` **不计**入禁则 —— 本项目正文以 `·` 作分隔符起头是**合法写法**。

依赖：`pymupdf`（本脚本**不进** `validate_career_dna.py` 的闸门链 —— 闸门须在 `python3 -S -E`
下以纯标准库运行；本探针是**独立的出包后检查**）。

用法
----
    python3 check_pdf_kinsoku.py <pdf> [<pdf> ...] [--show-text]
退出码：0 = 全部 0 命中；1 = 有命中（须文本层规避：改写该处词序使标点不落行首）；2 = 参数缺失。

**隐私分流（v2.41.2 · 默认脱敏）**
----
命中位置**默认只报「页码 + 厘米坐标」**，不打印该行原文 —— 投递件 PDF 含真实 PII，
一旦把行原文打进对话/日志，等于把简历正文外泄给推理侧（事故复盘）。
需要看原文定位时**显式**加 `--show-text`，且**只应在匿名渲染件上使用**。
"""
import re
import sys

try:
    import pymupdf
except ImportError:                                  # pragma: no cover
    sys.stderr.write("需要 pymupdf：pip install pymupdf\n")
    sys.exit(2)

# 禁则标点（行首不应出现）—— 不含 `·`（本项目合法行首分隔符，见 docstring）
BANNED_LEAD = "，。、；：？！）】》」』〕〉｝］＞’”‛,.;:!?)]}>"
FP_DOTS = re.compile(r"^[.\s]+\d*$")                 # 目录引导线（可带页码尾）
FP_WATERMARK = re.compile(r"仅[供为]招聘评估使用")     # 平铺水印片段


def scan(path: str):
    """→ [(页码, bbox, 行原文)]。原文**仅留在内存**，是否打印由 `--show-text` 决定。"""
    doc = pymupdf.open(path)
    hits = []
    for pno, page in enumerate(doc, 1):
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:               # 0 = 文字块
                continue
            for line in block["lines"]:
                s = "".join(sp["text"] for sp in line["spans"]).strip()
                if not s:
                    continue
                if FP_DOTS.match(s) or FP_WATERMARK.search(s):
                    continue                          # 已知假阳性
                if s[0] in BANNED_LEAD:
                    hits.append((pno, line["bbox"], s))
    return hits


def _loc(bbox) -> str:
    """bbox → 「x=…cm y=…cm」（PDF 点为 1/72 英寸；1cm = 28.35pt）。"""
    x0, y0 = bbox[0], bbox[1]
    return f"x={x0 / 28.35:.2f}cm y={y0 / 28.35:.2f}cm"


def main(argv):
    show_text = "--show-text" in argv
    paths = [a for a in argv[1:] if not a.startswith("-")]
    if not paths:
        sys.stderr.write(__doc__)
        return 2
    total = 0
    for p in paths:
        hits = scan(p)
        total += len(hits)
        print(f"[{'ok ' if not hits else 'HIT'}] {p} :: 行首标点 {len(hits)} 处")
        for pno, bbox, s in hits:
            if show_text:
                print(f"        p{pno}: {_loc(bbox)} | {s[:70]}")
            else:
                print(f"        p{pno}: {_loc(bbox)}")
    print(f"\n合计 {total} 处")
    if total and not show_text:
        print("（默认不输出原文；定位用 --show-text，且只对匿名渲染件使用）")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
