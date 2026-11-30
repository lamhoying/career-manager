#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_resume_i18n.py —— 中英简历一致性探针（v2.41.4）

背景
----
`03_resume_en_template.md` 头部要求「英文版为中文版的忠实翻译 —— 事实/数字/时间线零漂移」，
但 v2.41.4 之前**没有任何执行手段**：闸门 46 个告警名无中英类，导出管道 L1/L2 只跑 PDF，
Delivery Checklist 的「数字与 Career DNA 一致」针对的是简历 vs 真源，不是 02 vs 03。
实际事故：公司名拼音**漏一个字母**（漏后仍是合法拼写，且恰好是另一个合法地名）、
「24 小时」在英文中弱化为 `around the clock`、
「业务侧约束」被译成「技术侧反制」（语义方向反转）、限定词整体丢失 —— 全靠人工通读才发现。

能抓什么（并诚实标注抓不到的）
------------------------------
✅ 骨架对齐（H2 / H3 数量）
✅ 条目数对齐（段外条目 / 段外段落 / 每个 H3 段的 bullet 与**裸行段落**）
✅ 量化漂移（逐条比对**数字 token 集合**，归一化后比较）
✅ 标题漏译（H3 中文字数多而英文词数过少）
⚠️ 专名表缺失（WARN，非错误）
❌ 抓不到：专名拼写（漏一个字母仍是合法拼写）、语义方向（攻守关系反转）、概念缺失（限定词丢失）
   ⇒ 这三类必须靠 mode_d「L3 中英对照」的三个固定人工动作。

关键设计（勿删）
----------------
项目经历的 `**项目背景 / 核心贡献 / 项目成果**` 是**裸行注记段落**，不是 bullet，
而量化最密集的位置恰在此处。v2.41.4 首版只比对 bullet ⇒ 反例实测漏掉「N 小时 → M 小时」。
因此 `parse()` 必须把段落单列（`blocks[i][2]` / `loose_p`），并纳入数字比对。

某段条目数不等时**跳过该段的数字比对** —— 否则错位会制造大量假阳性（反例实测）。

用法
----
    python3 check_resume_i18n.py <02_resume_cn.md> [<03_resume_en.md>] [--json] [--lenient]

    --lenient  丢弃 0–9 的孤立单位数（只保留区间 / 小数 / ≥10 的整数）。
               用于**历史包**或本地化改写较多的场景（`四级`↔`Level 4`、`从 0 到 1`↔`from scratch`）；
               新包自检请用默认严格模式。

    省略第二参数时，取第一参数同目录下的 `03_resume_en.md`。

退出码
------
    0 = 全部通过（可含 WARN）
    1 = 存在差异（骨架 / 条目数 / 段落数 / 数字 / 标题漏译）
    2 = 参数缺失或文件不存在

红线
----
只读、不改文件；**只输出定位与数字 token，不打印完整正文行**（避免把真实简历内容带进日志）。
"""
import json
import re
import sys
from pathlib import Path

H2_RE = re.compile(r"^##\s+(.+)$")
H3_RE = re.compile(r"^###\s+(.+)$")
BULLET_RE = re.compile(r"^\s*[-*]\s+(.+)$")
NUM_RE = re.compile(r"\d+(?:\.\d+)?(?:\s*[-–~—]\s*\d+(?:\.\d+)?)?")

CJK_RE = re.compile(r"[\u4e00-\u9fff]")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'\-]*")

TITLE_CJK_MIN = 8      # H3 中文至少这么多字，才检查英文是否过短
TITLE_WORD_MIN = 2     # 英文词数低于此值 ⇒ 疑似漏译

PROPER_NOUN_HINT = "EN proper nouns verified"


def _is_strong(tok: str) -> bool:
    """强信号数字：区间（6-9）、小数（1.5）、≥10 的整数。

    弱信号（0–9 的孤立单位数）在 `--lenient` 下丢弃 —— 历史包实测显示这类噪音主要来自
    **合理的本地化改写**：`四级` ↔ `Level 4`、`从 0 到 1` ↔ `from scratch`、
    `三层会议` ↔ `three-tier meetings`。默认（新包自检）仍全量比对。
    """
    if re.search(r"[-–~—]", tok):
        return True
    v = float(tok)
    return v >= 10 or v != int(v)


UNIT_MULT = {"万": 10000, "million": 1_000_000, "M": 1_000_000,
             "thousand": 1000, "K": 1000}


def norm_numbers(line: str, lenient: bool = False):
    """把一行里的数字归一化成可比集合。

    **先提取、后换算**（不要先做字符串替换再提取）—— 否则相邻两个「数值 + 单位」（其一含换算倍率）会在换算后
    粘成 `<前值>-<后值×倍率>`，被区间正则误判成「<前值>～<后值×倍率>」（历史包实测的假阳性）。

    归一化覆盖的等价写法：
      `<N> 年+` / `<N>+ years`      → N
      `1 万+` / `10,000+` / `1M`    → 10000 / 10000 / 1000000
      `<起>-<止> 个版本` / `<start>-<end> versions` → <起>-<止>
      `Top 10%` / `top 10%`         → 10
    单位只认**大写 M/K** 与 `million/thousand` —— 小写 `m` 多指月份（`8m`），换算会造假阳性。
    """
    s = line.replace(",", "").replace("，", "").replace("＋", "+").replace("+", "")
    out = []
    for m in NUM_RE.finditer(s):
        tok = m.group(0).replace(" ", "")
        um = re.match(r"\s*(万|million|M|thousand|K)", s[m.end():m.end() + 12])
        if um:
            try:
                val = float(tok.split("-")[0].split("–")[0])
                out.append(str(int(val * UNIT_MULT[um.group(1)])))
                continue
            except ValueError:
                pass
        out.append(tok)
    if lenient:
        out = [t for t in out if _is_strong(t)]
    return sorted(out)


def parse(md: str):
    """→ {h2, h3, blocks:[(title, [bullet...], [para...])], loose_b, loose_p}。

    `blocks` 按 H3 切段。H2 之下、首个 H3 之前的内容记入 `loose_*`（如职业定位段、技能节）。
    **段落（para）必须单列**：项目经历的「项目背景 / 核心贡献 / 项目成果」是裸行注记而非
    bullet，且是量化最密集的位置 —— v2.41.4 首版漏掉这一类，实测漏检「N 小时 → M 小时」。
    """
    out = {"h2": [], "h3": [], "blocks": [], "loose_b": [], "loose_p": []}
    cur_block = None
    in_comment = False
    for raw in md.splitlines():
        line = raw.rstrip()
        s = line.strip()
        # HTML 注释块（v2.41.7）：原先只跳过以 `<!--` 开头的行 ⇒ 多行注释的内部行
        # 被当成段落（实测一份 resume 的 4 个注释块 = 13 条假段落，section 计数全线报红）
        if in_comment:
            if "-->" in s:
                in_comment = False
            continue
        if s.startswith("<!--"):
            if "-->" not in s:
                in_comment = True
            continue
        if not s or s.startswith(">"):
            continue
        m2 = H2_RE.match(line)
        if m2:
            out["h2"].append(m2.group(1).strip())
            cur_block = None
            continue
        m3 = H3_RE.match(line)
        if m3:
            title = m3.group(1).strip()
            out["h3"].append(title)
            cur_block = [title, [], []]
            out["blocks"].append(cur_block)
            continue
        mb = BULLET_RE.match(line)
        if mb:
            text = mb.group(1).strip()
            (out["loose_b"] if cur_block is None else cur_block[1]).append(text)
            continue
        if not line.startswith("#"):
            (out["loose_p"] if cur_block is None else cur_block[2]).append(s)
    return out


def title_short(cn_title: str, en_title: str) -> bool:
    """H3 中文长、英文过短 ⇒ 疑似漏译（只比 `|` 前的名称段，跳过时间）。"""
    cn_head = cn_title.split("|")[0]
    en_head = en_title.split("|")[0]
    return (len(CJK_RE.findall(cn_head)) >= TITLE_CJK_MIN
            and len(WORD_RE.findall(en_head)) < TITLE_WORD_MIN)


def check(cn_path: Path, en_path: Path, lenient: bool = False):
    cn = parse(cn_path.read_text(encoding="utf-8"))
    en = parse(en_path.read_text(encoding="utf-8"))

    fails, warns = [], []
    pairs = []          # [(label, cn_text, en_text)]

    # ① 骨架：H2 / H3 数量
    if len(cn["h2"]) != len(en["h2"]):
        fails.append({"check": "h2-count",
                      "detail": f"中文 {len(cn['h2'])} 节 / 英文 {len(en['h2'])} 节"})
    if len(cn["h3"]) != len(en["h3"]):
        fails.append({"check": "h3-count",
                      "detail": f"中文 {len(cn['h3'])} 段 / 英文 {len(en['h3'])} 段"})

    # ② 条目数：段外 bullet / 段外段落 / 每段 bullet 与段落
    for key, label, chk in (("loose_b", "段外条目", "loose-bullets"),
                            ("loose_p", "段外段落", "loose-paras")):
        if len(cn[key]) != len(en[key]):
            fails.append({"check": chk,
                          "detail": f"{label} 中文 {len(cn[key])} / 英文 {len(en[key])}"})
        else:
            for j, (a, b) in enumerate(zip(cn[key], en[key]), 1):
                pairs.append((f"{label} #{j}", a, b))

    n = min(len(cn["blocks"]), len(en["blocks"]))
    for i in range(n):
        cn_t, cn_b, cn_p = cn["blocks"][i]
        en_t, en_b, en_p = en["blocks"][i]
        tag = f"H3 #{i + 1}"
        ok_b, ok_p = len(cn_b) == len(en_b), len(cn_p) == len(en_p)
        if not ok_b:
            fails.append({"check": "block-bullets",
                          "detail": f"{tag} 条目数 中文 {len(cn_b)} / 英文 {len(en_b)}",
                          "cn_title": cn_t[:40]})
        else:
            for j, (a, b) in enumerate(zip(cn_b, en_b), 1):
                pairs.append((f"{tag} 条目 #{j}", a, b))
        if not ok_p:
            fails.append({"check": "block-paras",
                          "detail": f"{tag} 段落数 中文 {len(cn_p)} / 英文 {len(en_p)}",
                          "cn_title": cn_t[:40]})
        else:
            for j, (a, b) in enumerate(zip(cn_p, en_p), 1):
                pairs.append((f"{tag} 段落 #{j}", a, b))

    # ③ 标题漏译
    for i in range(min(len(cn["h3"]), len(en["h3"]))):
        if title_short(cn["h3"][i], en["h3"][i]):
            fails.append({
                "check": "h3-title-short",
                "detail": f"H3 #{i + 1} 疑似漏译：中文 "
                          f"{len(CJK_RE.findall(cn['h3'][i].split('|')[0]))} 字 / 英文 "
                          f"{len(WORD_RE.findall(en['h3'][i].split('|')[0]))} 词",
                "cn_title": cn["h3"][i][:40],
                "en_title": en["h3"][i][:60],
            })

    # ④ 量化漂移
    for label, a, b in pairs:
        na, nb = norm_numbers(a, lenient), norm_numbers(b, lenient)
        if na != nb:
            fails.append({"check": "number-drift",
                          "detail": f"{label} 数字 中文 {na} / 英文 {nb}",
                          "cn_head": a[:24], "en_head": b[:34]})

    # ⑤ 专名表注释（WARN）
    if PROPER_NOUN_HINT not in en_path.read_text(encoding="utf-8"):
        warns.append({"check": "proper-noun-record",
                      "detail": f"缺少专名核对表注释（`<!-- {PROPER_NOUN_HINT}: ... -->`）"
                                f"⇒ 拼写无复用依据"})

    stats = {
        "h2": (len(cn["h2"]), len(en["h2"])),
        "h3": (len(cn["h3"]), len(en["h3"])),
        "bullets": (len(cn["loose_b"]) + sum(len(b) for _, b, _ in cn["blocks"]),
                    len(en["loose_b"]) + sum(len(b) for _, b, _ in en["blocks"])),
        "paras": (len(cn["loose_p"]) + sum(len(p) for _, _, p in cn["blocks"]),
                  len(en["loose_p"]) + sum(len(p) for _, _, p in en["blocks"])),
        "number_pairs": len(pairs),
    }
    return fails, warns, stats


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    as_json = "--json" in argv
    lenient = "--lenient" in argv
    if not args:
        sys.stderr.write(__doc__)
        return 2

    cn_path = Path(args[0])
    if not cn_path.is_file():
        sys.stderr.write(f"[error] 中文简历不存在: {cn_path}\n")
        return 2
    en_path = Path(args[1]) if len(args) >= 2 else cn_path.parent / "03_resume_en.md"
    if not en_path.is_file():
        sys.stderr.write(f"[error] 英文简历不存在: {en_path}\n")
        return 2

    fails, warns, stats = check(cn_path, en_path, lenient)

    if as_json:
        print(json.dumps({"cn": str(cn_path), "en": str(en_path),
                          "ok": not fails, "stats": stats,
                          "fails": fails, "warns": warns},
                         ensure_ascii=False, indent=2))
        return 0 if not fails else 1

    print(f"===== i18n 一致性探针 | {cn_path.name} ↔ {en_path.name}")
    print(f"  骨架   H2 {stats['h2'][0]}/{stats['h2'][1]} · H3 {stats['h3'][0]}/{stats['h3'][1]}")
    print(f"  条目   bullet {stats['bullets'][0]}/{stats['bullets'][1]} · "
          f"段落 {stats['paras'][0]}/{stats['paras'][1]}")
    print(f"  数字   已比对 {stats['number_pairs']} 条")
    if fails:
        print(f"\n  ✗ 差异 {len(fails)} 处：")
        for f in fails:
            print(f"    [{f['check']}] {f['detail']}")
            if "cn_title" in f:
                print(f"      中: {f['cn_title']}")
                print(f"      英: {f.get('en_title', '—')}")
            if "cn_head" in f:
                print(f"      中: {f['cn_head']}")
                print(f"      英: {f['en_head']}")
    else:
        print("\n  ✓ 骨架 / 条目数 / 段落数 / 量化 全部一致")
    for w in warns:
        print(f"  ⚠ [{w['check']}] {w['detail']}")
    print("\n  （本探针不判断语义方向与专名拼写 —— 须走 mode_d「L3 中英对照」的三个固定动作）")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
