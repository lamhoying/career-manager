#!/usr/bin/env python3
"""简历 **素材用量探针**（v2.41.3 新增）—— 出包前的「有没有漏用素材」检查器。

**为什么需要它**：此前判断「这版简历是不是太薄」只有两条路径 —— ① 看 PDF 觉得空
（含 PII，已因隐私原因禁止）；② 人肉回忆真源里还有什么没用。两者都不可靠：
曾有投递包「删除过度」，删掉了若干对目标岗真正适配的素材，
直到复核环节才发现。

**判据性质（重要）**
本脚本**不设字数目标**，只说「与你自己的历史包相比，这一节明显偏薄」+「真源里有几个
项目在简历中找不到引用」。**「不适配」是完全合法的结论** —— 允许留白，禁止为达标注水。
任何补充都必须带真源锚点（文件 + 条目号），无锚点不得入稿。

判据
----
1. **用量**：逐节中文字数 vs 参照包同节中位数。偏离 < −25% ⇒ 偏空；> +40% ⇒ 偏满。
   参照默认扫 `resume-outputs/*/deliverables/02_resume_cn_final.md`（不含本包自身）。
2. **覆盖**：解析真源 `## 项目 N：<标题>`，按「中文片段最长公共子串」判定该项目的素材
   是否在简历中出现。判据 = 任一中文片段 `LCS ≥ 3` 且 `LCS / 片段长 ≥ 0.30`。
   ⚠️ **纯字面匹配、不做语义判断** —— 命中不代表用对了，未命中也不必然等于漏用。
   `[ ]` 是**提示你去写理由**，不是「必须补」。

用法
----
    python3 check_resume_volume.py <final.md> [--source <03_projects.md>]
                                            [--ref-dir <resume-outputs>]
                                            [--json]
退出码：0 = 正常（含"未使用"提示，不阻断）；2 = 参数 / 文件缺失。
"""
import json
import re
import sys
from pathlib import Path
from statistics import median

CJK = re.compile(r"[\u4e00-\u9fff]")
SEC = re.compile(r"^## (.+)$", re.M)
PROJ = re.compile(r"^## 项目\s*\d+：(.+)$", re.M)

LOW_RATIO = -0.20          # 合计偏空阈值（合计比单节稳，故比节级紧）
HIGH_RATIO = 0.25          # 合计偏满阈值
LCS_MIN = 3                # 片段命中最小公共子串
LCS_RATIO = 0.30           # 片段命中最小占比

# 分节容忍带（下界, 上界）—— 依据 10 个历史包实测方差设定
# **为什么不能统一阈值**：`技能与认证` / `职业定位` / `核心能力` 是**风格节**，字数取决于
# 写作者偏好（技能详列 vs 概列可差 2 倍），用统一阈值会大量误报 —— 实测 10 包中 4 包误报。
# 真正承载「素材用量」信号的是 `工作经历` 与 `项目经历`，故这两节容忍带最紧。
SECTION_TOL = {
    "工作经历": (-0.25, 0.35),
    "项目经历": (-0.30, 0.40),
    "职业定位": (-0.40, 0.50),
    "核心能力": (-0.40, 0.60),
    "技能与认证": (-0.50, 0.70),
    "教育背景": (-0.50, 0.50),
}

# 只用于提示、不参与判定的「节名白名单」（合并统计时忽略）
SECTIONS = ["职业定位", "核心能力", "工作经历", "项目经历", "教育背景", "技能与认证"]

# 异构节名归并：Pack C 转岗版用「代表项目」，与「项目经历」同桶对照
ALIAS = {"代表项目": "项目经历", "技能": "技能与认证", "专业技能": "技能与认证"}


def cjk_len(s: str) -> int:
    return len(CJK.findall(s))


def split_sections(md: str):
    """→ {节名: 正文字数}（先剥 HTML 注释；按 `## ` 切分；首个 H2 之前归入 `头部`）。"""
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)      # 注释不计入字数（working 版与定稿才可比）
    marks = [(m.start(), m.group(1).strip()) for m in SEC.finditer(md)]
    out = {}
    if marks and marks[0][0] > 0:
        out["头部"] = cjk_len(md[:marks[0][0]])
    for i, (pos, name) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(md)
        key = ALIAS.get(name, name)
        out[key] = out.get(key, 0) + cjk_len(md[pos:end])
    return out


def lcs_len(a: str, b: str) -> int:
    """最长公共子串长度（a 是片段，b 是整篇正文；只需 O(len(a)) 滚动）。"""
    best = 0
    for i in range(len(a)):
        for j in range(i + LCS_MIN, len(a) + 1):
            if a[i:j] in b:
                best = max(best, j - i)
            elif j - i > LCS_MIN:
                break
    return best


def project_hits(source_md: str, resume_md: str):
    """→ [{项目, 片段, 命中片段, lcs, ratio, used}]。"""
    out = []
    for m in PROJ.finditer(source_md):
        title = m.group(1).strip()
        # 中文片段（去掉括注里的补充，避免标题尾部稀释分母）
        body = re.sub(r"（[^）]*）", "", title)
        segs = [s for s in re.findall(r"[\u4e00-\u9fff]{2,}", body) if len(s) >= 2]
        best = (0, "", 0.0)
        for seg in segs:
            n = lcs_len(seg, resume_md)
            r = n / len(seg)
            if n >= LCS_MIN and r >= LCS_RATIO and n > best[0]:
                best = (n, seg, r)
        out.append({"project": title, "segments": len(segs),
                    "lcs": best[0], "matched": best[1],
                    "ratio": round(best[2], 2), "used": best[0] >= LCS_MIN})
    return out


def pkg_root(p: Path) -> Path:
    """定位投递包根目录（兼容 `包/xx.md` 与 `包/deliverables/xx.md` 两种摆法）。"""
    p = p.resolve()
    return p.parent.parent if p.parent.name == "deliverables" else p.parent


def ref_stats(ref_dir: Path, target: Path):
    """→ ({节名: [字数...]}, 样本数)。**排除本包**（含其 deliverables 下的定稿）。"""
    mine = pkg_root(target)
    buckets = {}
    n = 0
    for f in sorted(ref_dir.glob("*/deliverables/02_resume_cn_final.md")):
        if pkg_root(f) == mine:
            continue                                     # 本包自己的历史导出不得进参照池
        secs = split_sections(f.read_text(encoding="utf-8"))
        # 节名可能带后缀（如「<节名>（<后缀>）」）⇒ 前缀归并
        for name, cnt in secs.items():
            key = next((s for s in SECTIONS if name.startswith(s)), None)
            if key:
                buckets.setdefault(key, []).append(cnt)
        n += 1
    return buckets, n


def main(argv):
    args = argv[1:]
    pos = [a for a in args if not a.startswith("-")]
    if not pos:
        sys.stderr.write(__doc__)
        return 2
    target = Path(pos[0])
    if not target.exists():
        sys.stderr.write(f"找不到文件：{target}\n")
        return 2

    src = None
    if "--source" in args:
        src = Path(args[args.index("--source") + 1])
    else:
        for cand in [Path("career-dna/03_projects.md"), Path("../../career-dna/03_projects.md")]:
            if cand.exists():
                src = cand
                break

    ref_dir = None
    if "--ref-dir" in args:
        ref_dir = Path(args[args.index("--ref-dir") + 1])
    else:
        for cand in [Path("resume-outputs"), Path("../../resume-outputs")]:
            if cand.is_dir():
                ref_dir = cand
                break

    md = target.read_text(encoding="utf-8")
    cur = split_sections(md)
    payload = {"file": str(target), "sections": {}, "projects": []}

    print(f"===== {target}")

    # ---- ① 用量对照 ----
    stat, nsample = ({}, 0)
    if ref_dir:
        stat, nsample = ref_stats(ref_dir, target)
    print(f"\n[① 用量对照] 参照样本 = {nsample} 个历史定稿"
          + ("" if nsample else "（无参照，只做绝对量）"))
    print(f"  {'节':12}{'本包':>6}{'中位':>7}{'偏离':>8}")
    total_cur = total_med = 0
    for name in SECTIONS:
        v = next((c for k, c in cur.items() if k.startswith(name)), 0)
        if v == 0:
            continue
        med = int(median(stat[name])) if name in stat and stat[name] else None
        total_cur += v
        if med:
            total_med += med
            dev = (v - med) / med
            lo, hi = SECTION_TOL.get(name, (-0.25, 0.40))
            flag = " ⚠️ 偏空" if dev < lo else (" ⚠️ 偏满" if dev > hi else "")
            print(f"  {name:12}{v:>6}{med:>7}{dev:>+7.0%}{flag}")
            payload["sections"][name] = {"chars": v, "median": med, "dev": round(dev, 3),
                                         "tol": [lo, hi]}
        else:
            print(f"  {name:12}{v:>6}{'—':>7}{'—':>8}")
            payload["sections"][name] = {"chars": v, "median": None, "dev": None}
    if total_med:
        dev = (total_cur - total_med) / total_med
        flag = " ⚠️ 偏空" if dev < LOW_RATIO else (" ⚠️ 偏满" if dev > HIGH_RATIO else "")
        print(f"  {'合计':12}{total_cur:>6}{total_med:>7}{dev:>+7.0%}{flag}"
              f"   ← 判定以此行为准")

    # ---- ② 素材覆盖 ----
    if src and src.exists():
        hits = project_hits(src.read_text(encoding="utf-8"), md)
        unused = [h for h in hits if not h["used"]]
        print(f"\n[② 素材覆盖] 真源 = {src}（{len(hits)} 个项目；纯字面匹配，非语义判断）")
        for h in hits:
            mark = "[✓]" if h["used"] else "[ ]"
            extra = f"LCS={h['lcs']} 片段={h['matched']} 占比={h['ratio']:.0%}" if h["used"] else "未见引用"
            print(f"  {mark} {h['project'][:44]:46} {extra}")
            if not h["used"]:
                print(f"       ↳ 须在 01 报告「附录 C 素材覆盖清单」填理由（不适配 / 待补 / 已用但改写过度）")
        print(f"\n  未引用 {len(unused)} / {len(hits)} 项 —— **不是必须补**；"
              f"「不适配」是合法结论，禁止为凑量注水")
        payload["projects"] = hits
    else:
        print("\n[② 素材覆盖] 跳过（未找到 03_projects.md，可用 --source 指定）")

    print("\n（本探针不设字数目标、不改任何文件；补充须带真源锚点）")
    if "--json" in args:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
