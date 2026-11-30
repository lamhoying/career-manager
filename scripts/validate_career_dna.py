#!/usr/bin/env python3
"""
validate_career_dna.py - Career DNA 写入闸门（Write Gate）

对照 assets/career_dna_manifest.json（Career DNA 文件清单唯一定义源）
校验 career-dna/ 目录，检出污染 SSOT 的行为：

  P0  orphan              根目录出现未登记文件 —— 典型污染，如某次提问随手生成的策略稿
  P0  duplicate-content   跨文件出现长段落逐字重复 —— 双份维护漂移源
  P1  missing             manifest 声明但文件缺失
  P1  unregistered-dir    根目录出现未登记子目录
  P1  derived-part-drift  分区文件（regeneration.mode=partial）的派生区/手写区标题缺失
                          —— 典型事故：自动刷新把「手写区」整段吃掉，肉眼发现不了
  P1  undeclared-part     分区文件里出现 manifest 未声明的 Part
                          —— 与 derived-part-drift 构成双向护栏：一个防「丢」，一个防「偷偷加」
  P2  no-timestamp        派生资产（kind=derived）缺少生成时间戳
  P2  unresolved-anchor   文中的「NN_xxx.md」引用指向一个不存在也没登记的文件 —— 悬空证据指针
  P2  ghost-file-ref      文中的「路径形态 .md 引用」（无 NN_ 数字前缀 / 变量化路径）指向不存在的文件
                          —— 与 unresolved-anchor 互补：后者只认 NN_ 前缀家族，
                             本规则覆盖 `{track}_strategy.md` 这类「变量化路径」幽灵引用
  P2  stale-rule-ref      引用了真源（online_profile_generation.md）已不存在的规则编号
                          —— 典型事故：真源在 v2.7 重编号（R04+R08→R03 等），下游仍写旧号，
                             生成器找不到该规则 → 规则没有进入执行链，退化为模型默认行为
  P2  track-constraint-coverage
                          04b 中每个 TC 的 Position Constraint 段内「赛道条目数」
                          与 `10_career_tracks/` 实有赛道数不一致
                          —— 把模板里的「目录驱动」规则升级为可执行闸门
  P2  role-snapshot-schema knowledge/role_snapshots/ 的结构契约被破坏：
                          ① 段完整性（实例须含模板 8 段）
                          ② Track 取值真实性（受控取值须指向真实存在的赛道文件，或 none）
                          ③ 别名冲突（同一别名出现在 >1 个快照）
                          ④ Observed Companies 受控格式（公司名可解析 —— 「新赛道发现」判据的唯一输入）
                          —— knowledge/ 是唯一「无闸门、无索引、无生命周期」的增长型资产，
                             此前 Track 写成散文 → 人/脚本都归不了组
  P2  identity-layer-schema `07_career_identity.md` 的层契约被破坏：
                          ① 层完整性（5 层标题须齐）
                          ② Layer 2 非空（模板占位 / `[待声明]` ⇒ 未完成声明）
                          ③ Layer 2 的 Track 标注取值 ∈ 赛道文件名 ∪ {none}
                          ④ Layer 5 的收录标注取值 ∈ 本文 Layer 2 条目名 ∪ {none}
                          ⑤ Layer 4 引用的 TC 编号必须存在于 04b
                          —— 07 此前**无任何闸门覆盖**（本脚本 13 项校验均不碰它），
                             而它是全系统唯一「自由声明 + 无来源约束」的字段；
                             Layer 2 空值会让 Mode D / Online Profile 的硬身份锚点无兜底降级
  P2  skill-snapshot-schema knowledge/skill_snapshots/ 的结构契约被破坏：
                          ① 段完整性（实例须含模板 4 段）
                          ② 文件名 ↔ Domain 字段一致（受控命名：Domain 英文部分 → 去 & → 小写 → 空白折叠为 _）
                          ③ 索引一致性（README 存在时：目录每个快照须在索引登记；索引每行文件须存在）
                          ④ 未建档 Domain（读 04_skill_graph.md 的「Domain 分布总览」表，聚合一条）
                          —— 该层此前「无建档责任、无索引、无闸门」三缺（role 侧三者皆有）：
                             Mode D 观察到的能力域市场情报**无文件可流入**，建档链路从未接线
  P2  portfolio-output-schema   portfolio-outputs/ 的结构契约被破坏：
                          ① 索引双向一致（README 每行文件存在；每个案例在索引登记）
                          ② 必备节完整性（kind=case 实例 H2 ⊇ 模板必备集；模板中「可替换」节除外）
                          ③ 受控字段（Project 非空 / Variant ∈ {none} ∪ 索引登记值域 / Disclosure ∈ {对外,面试,内部}）
                          ④ 未登记 / 不合规案例**聚合一条**（不逐文件刷屏）
                          ⑤ 规模主谓红扫（「管理 N 人」且 N > 直接带团队上限 ⇒ 越界）
                          —— 该目录此前「无目录契约、无索引校验、无闸门」三缺
  P2  track-confidence-consistency
                           赛道置信度不自洽（v2.32.0）：
                           ① **分解式自洽** —— 各赛道文件 `| **Track Confidence（综合置信度）** | **N** | 分量×40% +
                              分量×35% + 分量×25% = … |` ⇒ `round(calc)` 必须 == cell（容差 ±0.5）
                           ② **表 ↔ 文件一致** —— `10_career_tracks/README.md` 的**优先级表**与 **Track 导航表**
                              两表 `Confidence` 列均须等于对应赛道文件的最终值（本次漂移正是两表各漏一处）
                           —— ⚠️ **误报边界**：只在「同段内能同时解析出三个分量 + 结果」时比对；
                              分解式缺失 / 写法自由 / cell 为区间者 ⇒ **skip 并打印「未校验」**，**不得报 P2**
                              （否则自由格式会被判成不一致，重演 那类假阳性）
                           —— ⚠️ **只查数值一致性，不查排序合理性**（优先级序属人定）
   P2  track-strategy-schema
                           赛道文件缺 `## Track Strategy` 段，或段内 `### S1.`–`### S4.` 不全（v2.32.0）
                           —— 该段此前**闸门零覆盖**（全库检索 `Track Strategy` 0 命中）；
                              实测曾出现「某成果指标 X→Y 天」被当作独立项目 / 故事条目引用的悬空写法
                           —— 只做**段形校验**（存在 + S1–S4 齐全）；引用编号与真源的核对属第二阶段
   P2  gate-check-registry  manifest `gate_checks` 登记的校验项，在源码中**找不到对应实现**（族元校验）
                           —— 本项存在的理由：**「声明了机制却无实现」是反复出现的病根**
                              （`stale` 取值 / `track-confidence-consistency` 均属此族）；
                              用闸门自查「登记了但没实现」，把这类空声明变成可机械检出
  P2  weight-sum          manifest 的 weight 合计 ≠ 100（权重语义 = 占整体完整度的百分比）
                          —— 新增文件后未同步重分配 ⇒ 09 报表分母与各模块「权重 %」标注无法据以手算复核
                             （v2.11.0 加入 13 号文件时漏做重分配，合计漂到 105 且此后 10 个版本无人发现）
  P2  write-target-drift  「写入 01 报告 Part N」类落点声明指向 canonical 不存在的章节
                          —— 01 报告的 Part 骨架会随版本演进（如 Part 4.5 已合并进 Part 4），
                             但下游「写入 X Part N」的声明不会自动跟着改 → 落点悬空：
                             生成时写进不存在的节，或静默丢字段（A3 类 bug 的机械化捕获）
                          —— 只覆盖**显式写了 01 目标文档 + 写入类动词**的声明；「依据 01 Part N」
                             这类**读取引用**不在本规则内（它是 read-ref，不是落点）
  P2  pdf-glyph-coverage  会被 PDF 渲染的文本里出现「字体无字形 ∧ 降级表也没有」的字符
                          —— 合册 / 简历 PDF 由 reportlab **直接绘制**（非 HTML→PDF），**无字体回退**：
                             字符不在字体 cmap 里 ⇒ 画不出、**不报错、文本层也不留痕**
                             （**静默丢字**，比降级更危险 —— 肉眼与文本提取都可能看不出）。
                             另兼扫两事：① 字体是否仍覆盖「必保字形清单」（补字体后的回归护栏）；
                                          ② U+FFFD（REPLACEMENT CHARACTER）= **数据损坏**，单独报
                          —— 豁免（不报）：不可见 / 格式符 / 装饰类（emoji）—— 判据见 GLYPH_EXEMPT_CATS
  P2  format-source-consistency
                          「版式真源」三点的常驻一致性被破坏（种子 ↔ canonical ↔ 产物）：
                          ① 种子分类完整性 —— 每个种子须自证类别，三类标记**恰有其一**：
                             `遗留副本（Legacy Copy）` / `版式真源（Format Source · 内联）` /
                             `声明真源（Format Source · 契约）`
                          ② 薄壳 ⊆ canonical —— 薄壳声明的「版式唯一定义源」须存在，
                             且薄壳 H2 ⊆ canonical H2（薄壳只准留骨架）
                          ③ 落盘名映射完备 —— 每个落盘名只由**一个**真源声明，
                             且声明集合与 `mode_d` §Pack A–D 清单**双向**一致
                          ④ 产物 ⊇ 真源 —— `resume-outputs/{JD}/`（旧代际豁免）产物的 H2
                             须 ⊇ 其真源 H2；落盘名不在映射内即报。
                             **必备侧须尊重真源自身的标注（v2.26.0）**：
                             含 `{{…}}` / `{…}` / `[…]` 的标题 = 生成时填入的内容 ⇒
                             占位段转 `.*` 按**模式匹配**（非字面量比对）；
                             含 `条件必填` / `可选` 的标题 = 模板已自证「非常备」⇒ **不计入必备集**
                          —— v2.23.3 的「薄壳化」只把一致性写进**刀内一次性断言**（下刀起失效，）；
                             `resume-outputs/` 产物侧此前**零校验**；
                             无 canonical 的长尾（`XX_learning_roadmap` / `XX_transition_*`）
                             此前**无人对账**。三类标记即「薄壳 / 真源」二元识别的**唯一判据**
                             —— 按头部标记识别，**禁硬编码文件名清单**

本脚本 **只报告、绝不修改任何文件**。裁决与处置由调用方（AI/用户）执行：
  - orphan / unregistered-dir → 移入 career-dna/_inbox/（草稿区）或走 manifest 登记
  - duplicate-content        → 指定 SSOT 归属方，另一方改为指针
  - derived-part-drift       → 从模板重建缺失分区（手写区有内容时须先抢救）
  - undeclared-part          → 补登记到 manifest 的 regeneration.*_parts，或删掉该 Part
  - ghost-file-ref           → 改正引用路径，或按登记流程真实创建该文件
  - stale-rule-ref           → 把引用改为真源现行编号（真源 = online_profile_generation.md 的 `### Rule Rxx`）
  - track-constraint-coverage → 按 `10_career_tracks/` 实有赛道，逐条补齐缺失的赛道条目
  - role-snapshot-schema     → 补段（或按模板重建）；Track 改为受控取值（解释移入 Track Note）；
                               别名冲突须人工判定归属，不得两边都留；
                               Observed Companies 只放公司名，说明移入 `` 括注（未标注公司写 unknown）
  - identity-layer-schema    → 补层（或按模板重建）；Layer 2 未声明须走 Mode A Step 8 采集协议
                               （**不得代填** —— 违 R01）；Track / 收录标注改受控取值；
                               Layer 4 的 TC 编号回 04b 核对
  - skill-snapshot-schema    → 补段（或按模板重建）；文件名改为 Domain 字段转名；补 README 索引；
                               未建档 Domain 走 Mode A Step 9.6（**只搬用户数据，禁代填市场情报**）
  - portfolio-output-schema  → 补 3 受控字段 / 补必备节 / 回 README 补登记行（或标 kind）；
                               规模主谓按 12_portfolio_candidates.md 口径改写
                               （规则真源 = references/portfolio_outputs.md）
  - weight-sum               → 重分配 manifest 权重使合计恰为 100（新增文件时必须同步做，四件套第 ③ 步）
  - write-target-drift       → 把落点改为 canonical 01 报告的现行章节
                               （真源 = references/pack_templates/01_jd_match_report_template.md 的标题骨架）
  - pdf-glyph-coverage      → 缺字形：优先补进 `export_resume.py` 的 `_ARROW_FALLBACK`（ASCII 近似），
                              或走 `build_cn_font.py --build --out <DIR>`（再 `--install <DIR>`） 补**真字形**；
                              U+FFFD：按上下文**复原原文**（**不得**当字形缺失处理）
                              （必保字形真源 = build_cn_font.py 的 `CHECKLIST`；降级表真源 = export_resume.py）
  - format-source-consistency → 无标记 / 多标记：按三类补**恰一个**头部标记；
                               薄壳越界：把薄壳多出的 H2 删掉（薄壳只留 canonical 骨架），
                               或该章节确属新增 ⇒ 先加进 canonical 再留骨架；
                               指针不可达：改正「版式唯一定义源」路径；
                               落盘名不一致：先定**谁是真源**，再改 mode_d §Pack 清单或种子声明行
                               （**落盘名声明行只准出现落盘名**，说明文字另起一行）；
                               产物越界：按真源补章节；旧代际实例豁免面**只允许收缩**
                               （`RESUME_OUTPUT_GATE_FROM` 只准前移）

退出码：存在 P0/P1 → 1；仅有 P2 或无问题 → 0。

Usage:
    python3 validate_career_dna.py [career-dna_directory]
    python3 validate_career_dna.py            # 默认 ./career-dna
"""

import ast
import json
import re
import struct
import sys
import unicodedata
from pathlib import Path

MANIFEST_REL = Path("assets") / "career_dna_manifest.json"

# 视为"长段落"的最小字符数（归一化后）——低于此长度的重复多属通用措辞，不报
DUPLICATE_MIN_CHARS = 80

TIMESTAMP_RE = re.compile(r"\d{4}-\d{2}-\d{2}")
TIMESTAMP_KEYS = (
    "Last Generated",
    "Last Updated",
    "生成时间",
    "最近生成",
    "Source Files Version",
    "源文件版本",
)

# 分区文件的 Part 标题（## Part 3: xxx / ## Part 3 xxx）
PART_HEADING_RE = re.compile(r"^#{2,3}\s*Part\s+(\d+)\b", re.MULTILINE)

# 文内引用到的 career-dna 风格文件名（NN_xxx.md / NNx_xxx.md）
ANCHOR_RE = re.compile(r"(?<![\w/.-])(\d{2}[a-z]?_[A-Za-z0-9_]+\.md)")

# 单次投递产物（resume-outputs/{JD}/ 下）的固定文件名 —— 被 04/05/01 等正文正常引用，
# 不属于 career-dna 悬空锚点，检出时跳过。
JD_OUTPUT_NAMES = frozenset(
    {
        "01_jd_match_report.md",
        "02_ats_resume.md",
        "02_resume_cn.md",
        "03_boss_resume.md",
        "03_resume_en.md",
        "04_gap_analysis.md",
        "04_interview_pack.md",
        "05_answer_cards.md",
        "06_upgrade_plan.md",
        "07_boss_greeting.md",
    }
)

# ---- P2 ghost-file-ref 相关 ----
# 反引号内的「路径形态 .md 引用」。ANCHOR_RE 只认 NN_ 数字前缀家族，变量化路径
# （如 `{track}_strategy.md`）天然逃逸；本规则覆盖这一类幽灵引用。
# `+`（非 `*`）：`` `.md` `` 这类**退化 token**（点前零字符）不是文件名 ——
# 判据自述里常出现它（「任何 `.md` 引用混入即被误提取」），用 `*` 会把它当引用报出来。
GHOST_REF_RE = re.compile(r"`([^`\n]+\.md)`")

# 这些前缀指向 career-dna/ 之外的资产（skill 自带目录、单次投递产物），不参与本规则
GHOST_SKIP_PREFIXES = (
    "resume-outputs/",
    "portfolio-outputs/",
    "assets/",
    "knowledge/",
    "references/",
    "scripts/",
    "application-tracker/",
    # v2.33.0（/ ）：扫描面扩到 `references/` 与 `10_career_tracks/` 后，
    # 这两处文档引用的「工作区 / 产物空间」路径才算暴露出来。以下四类**恒在 skill 之外**，
    # 无法也用不着按任何基准解析 —— 归入 skip 而不是白名单（白名单是「文件」级，这里是「空间」级）。
    "deliverables/",       # 投递包内净化产物（相对包根书写）
    "memory/",             # 工作区记忆层（`memory/archives/判据存档.md` 等）
    ".workbuddy/",         # 工作区治理目录（待办清单 / 脚本）
    "role_snapshots/",     # `career-dna/knowledge/role_snapshots/` 的简写形态（固定目录名，允许略写）
    "http",
)

# 「编号二选一」写法：`07/08_boss_greeting.md`（编号随 Pack 变化，A=07 / B=08）。
# 不是目录分隔符 —— 拆开后取后半再判真伪，否则整条会被当成「不存在的子目录」。
GHOST_ALT_NO_RE = re.compile(r"^\d{2}/\d{2}_")

# 派生落盘名：`02_resume_cn_final.md` 由 `02_resume_cn.md` 净化派生（的产物名）。
GHOST_FINAL_SUFFIX = "_final.md"

# 显式白名单：模板名 / 命名模式 / 位于其他目录的固定文件名。
# 与 JD_OUTPUT_NAMES 同级声明 —— 白名单只允许在这里扩，不要在判断逻辑里写特例。
GHOST_REF_WHITELIST = frozenset(
    {
        "README.md",
        "SKILL.md",
        "01_application_index.md",
        "02_status_definitions.md",
        "XX_case.md",
        "XX_portfolio.md",
        "XX_interview_pack.md",
        "XX_answer_cards.md",
        "XX_upgrade_plan.md",
        "XX_gap_analysis.md",
        "XX_transition_resume_cn.md",
        "XX_transition_resume_en.md",
        "XX_transition_feasibility.md",
        # v2.23.4：与 XX_transition_* 同族的同目录种子模板名（漏登记 ⇒ 任何引用它都成「幽灵」）
        "XX_learning_roadmap.md",
        # v2.23.3：仓库根固定文件 + Pack B/C 的「按编号落盘名」（运行期产物，非 skill 文件）
        "CHANGELOG.md",
        "06_gap_analysis.md",
        "07_upgrade_plan.md",
        "08_boss_greeting.md",
        "{Company}_{Role}.md",
        "{role_name}.md",
        "{domain_name}.md",
        "{track}.md",
    }
)


# ---- P2 stale-rule-ref 相关 ----
# 规则编号真源 = online_profile_generation.md 的 `### Rule Rxx` 标题集合。
# 引用形态如 R01 / R07 / R01-R07（区间两端各命中一次，均须有效）。
RULE_DEF_RE = re.compile(r"^#{2,4}\s*Rule\s+(R\d+)", re.MULTILINE)
RULE_REF_RE = re.compile(r"(?<![A-Za-z0-9])R(?:0[1-9]|1[0-9])(?![0-9])")


# ---- P2 track-constraint-coverage 相关 ----
# 04b 的「Position Constraint」段：每个 TC 一段，段内按赛道逐条列「定位 / 禁止 / 推荐」。
# 判据：段内赛道条目数 == career-dna/10_career_tracks/ 下 .md 文件数（不含 README）。
POSITION_SECTION_RE = re.compile(r"^#{3,5}\s*Position Constraint\b", re.MULTILINE)
ANY_HEADING_RE = re.compile(r"^#{1,5}\s+\S")
BOLD_LABEL_RE = re.compile(r"^\s*\*\*(?P<label>[^*]+?)\*\*\s*(?P<rest>.*)$")
FIELD_LABEL_RE = re.compile(r"^\s*[:：]?\s*(定位|Position)\s*[:：]")
FIELD_ONLY_RE = re.compile(r"^\s*[:：]?\s*$")


# ---- P2 role-snapshot-schema 相关 ----
# knowledge/role_snapshots/ 是市场情报层（非 Career DNA SSOT），此前无任何闸门覆盖。
# 段清单 = assets/templates/knowledge/role_snapshot.md 的 H2 集合（模板为真源）。
ROLE_SNAPSHOT_SEGMENTS = (
    "Role Capability Model",
    "Hiring Intelligence",
    "JD 观察记录",
    "能力频率统计",
    "公司分布",
    "Persona Statistics",
    "Common Capability Transitions",
    "Trend Intelligence",
)

# 迁移白名单：建于模板升级之前的旧实例，段标题未齐属已知历史缺口。
# 采用「先上闸门、后补数据」——若先把数据补齐再上闸门，缺口将永远不被记录。
# 随下次 JD 观察自然补齐后，从此名单移除（白名单只允许收缩）。
ROLE_SNAPSHOT_MIGRATION_WHITELIST = frozenset(
    {
        "art_project_manager.md",
        "crm_implementation_consultant.md",
        "it_business_partner.md",
        "presales_technical_pm.md",
        "scrum_master.md",
        "studio_game_pm.md",
    }
)

RS_TRACK_RE = re.compile(r"^- \*\*Track（职业赛道）\*\*:\s*(.+?)\s*$", re.MULTILINE)
RS_ALIAS_RE = re.compile(r"^- \*\*Aliases（别名）\*\*:\s*(.+?)\s*$", re.MULTILINE)
RS_COMPANIES_RE = re.compile(r"^- \*\*Observed Companies（已观察公司）\*\*:\s*(.+?)\s*$", re.MULTILINE)

# ④ Observed Companies 受控格式（v2.17.0）
# 为什么需要：该字段解析出的「不同公司数」是「新赛道发现」判据的**唯一输入**
# （mode_d §Step 10 C 第 7 条）。一旦写成自由文本，计数会**静默失真** ——
# 最危险的不是报错，而是把说明平铺成 ` · ` 串后**凭空多出一家公司**，从而误触发新赛道发现。
# 可判定范围（诚实的边界）：本项只覆盖「把说明平铺进公司名」的可判定形态
# （token 内含 `：，/；,` 等散文标点，或长度超出公司名常理）；
# `名A · 名B` 与 `公司名 · 业务线名` 在格式上不可区分，只能靠规则文本约束，不在闸门判定内。
RS_COMPANY_SPLIT_RE = re.compile(r"[·+、]")
RS_COMPANY_PAREN_RE = re.compile(r"（[^）]*）|\([^)]*\)")
COMPANY_TOKEN_MAX_LEN = 20
COMPANY_TOKEN_BAD_CHARS = ("：", "，", "/", "；", ",")


# ---- P2 write-target-drift 相关 ----
# 「写入 01 报告 Part N」类**落点声明**的可判定子集（语义检查 L1：固定句式的机械化）。
# 唯一定义源 = references/pack_templates/01_jd_match_report_template.md 的标题骨架；
# `## Part N` 为顶层节，`### N.M` 为子节。
# 边界（诚实的范围）：只在**同一行**内做「目标文档 + 邻接 Part」的邻接匹配，且要求写入类动词。
# 之所以要「邻接」而非「同行」：一行里可能同时出现**别的文档**的 Part
# （如 `Part 10（反向尽调）… 落 `01` Part 2.2`），同行即判定会把 `Part 10` 误判成 01 的节。
REPORT01_TEMPLATE_REL = Path("references") / "pack_templates" / "01_jd_match_report_template.md"
WRITE_VERB_RE = re.compile(r"写入|写到|落到|落\s|输出到|归入|记入|写进")
REPORT01_TARGET_RE = re.compile(
    r"(?<![\dA-Za-z])01(?:_jd_match_report(?:\.md)?)?(?![\d])|JD\s*Match\s*Report"
)
PART_REF_RE = re.compile(r"Part\s+(\d+)(?:\.(\d+))?")
# 01 目标与 Part 之间允许的「间隔」：仅标记符/空白，且有长度上限
PART_REF_GAP_RE = re.compile(r"^[\s`*:：>_\-—【】\[\]]*$")
PART_REF_GAP_MAX = 14
# ---- P2 identity-layer-schema 相关 ----
# 07_career_identity.md 此前无任何闸门覆盖（13 项校验均不检查它）。
# 本项覆盖可机械化的五类：层完整性 / Layer 2 非空 / Track 取值 / 收录标注引用 / TC 编号存在性。
IDENTITY_LAYERS = (
    "Layer 1: Professional Identity",
    "Layer 2: Career Positioning",
    "Layer 3: Career Narrative",
    "Layer 4: Capability Priority",
    "Layer 5: Non-Positioning Statement",
)
ID_TRACK_RE = re.compile(r"（Track:\s*(.+?)\s*）")
ID_LISTED_RE = re.compile(r"（收录于 Layer 2:\s*(.+?)\s*）")
ID_TC_RE = re.compile(r"(?<![A-Za-z0-9])TC(\d{3})(?![0-9])")
# 未填写的模板占位（`[赛道文件名 | none]` 等）不报「取值非法」——由 Layer 2 非空检查统一报。
ID_PLACEHOLDER_PREFIX = ("[", "{", "<")

# ---- P2 skill-snapshot-schema 相关（v2.22.0） ----
# knowledge/skill_snapshots/ 此前「无建档责任、无索引、无闸门」三缺（role 侧三者皆有）——
# 实测 Domain 数量远多于快照数量，Mode D 观察到的市场情报无处可流。
# 段清单 = assets/templates/knowledge/skill_snapshot.md 的 H2 集合（模板为真源）。
SKILL_SNAPSHOT_SEGMENTS = (
    "能力列表及市场情报",
    "JD 观察记录",
    "关联能力矩阵",
    "趋势观察",
)

# 迁移白名单：建于 v2.22.0 建档链路之前的旧实例（当前仅 project_management.md，
# 其 H2 齐全 ⇒ 实际不需豁免，钩子保留以备后续）。**白名单只允许收缩**。
SKILL_SNAPSHOT_MIGRATION_WHITELIST = frozenset({"project_management.md"})

# `- **Domain（领域）**: Project Management（项目管理）`
SS_DOMAIN_RE = re.compile(r"^- \*\*Domain（领域）\*\*:\s*(.+?)\s*$", re.MULTILINE)
# README 索引表内的相对链接 `[x.md](x.md)`
SS_INDEX_LINK_RE = re.compile(r"\]\(([^)/]+\.md)\)")
# `04_skill_graph.md` 的 `## Domain 分布总览` 表（要求「能力数」列是数字 ⇒ 天然排除表头行）
SS_OVERVIEW_HEAD_RE = re.compile(r"^##\s*Domain 分布总览\s*$")
SS_OVERVIEW_ROW_RE = re.compile(r"^\|\s*([A-Za-z][A-Za-z& ]*?（[^）]+）)\s*\|\s*\d+\s*\|")


# ---- P2 portfolio-output-schema 相关（v2.23.0 · 作品集案例库） ----
# portfolio-outputs/ 此前「无目录契约、无索引校验、无闸门」三缺——
# 该目录在 skill 全库 grep 零命中，写入其中的文件不受任何一致性检查。
# 规则真源 = references/portfolio_outputs.md（目录契约 / 案例 schema / 披露分级 / 索引契约）。
# 必备节清单 = assets/templates/resume-outputs/XX_portfolio.md 的 H2 集合（模板为真源，禁脚本内另写）。
PORTFOLIO_TEMPLATE_REL = Path("assets") / "templates" / "resume-outputs" / "XX_portfolio.md"
PF_FIELD_RE = re.compile(r"^>\s*\*\*(Project|Variant|Disclosure)\*\*:\s*(.+?)\s*$", re.MULTILINE)
PF_DISCLOSURE_VALUES = frozenset({"对外", "面试", "内部"})
PF_VARIANT_NONE = "none"
PF_INDEX_LINK_RE = re.compile(r"\]\(([^)/]+\.md)\)")
PF_REPLACEABLE_MARK = "可替换"
PF_DIRECT_TEAM_MAX = 6
PF_SCALE_VERB_RE = re.compile(r"(管理|带领|负责|统筹)\s*(\d+)\s*人")


# ---- P2 format-source-consistency 相关（v2.23.4/ ） ----
# 缺口：`assets/templates/resume-outputs/` 的「种子」分三类（薄壳 / 内联真源 / 声明真源），
# 此前**无任何闸门覆盖** ——「种子是否还能对上 canonical」「产物是否还含 canonical 的章节」
# 只靠一次性人工断言（v2.23.3 刀 F 的 54 断言跑在**刀内脚本**里 ⇒ **下刀起失效**）；
# `resume-outputs/` 产物侧**零校验**。本规则把「版式源一致性」变成常驻检查（4 子项见 docstring）。
SEED_DIR_REL = Path("assets") / "templates" / "resume-outputs"
FS_MARKER_LEGACY = "遗留副本（Legacy Copy）"
FS_MARKER_INLINE = "版式真源（Format Source · 内联）"
FS_MARKER_DECLARED = "声明真源（Format Source · 契约）"
FS_MARKERS = (FS_MARKER_LEGACY, FS_MARKER_INLINE, FS_MARKER_DECLARED)
# 标记只须出现在**文件头部**（沿用 no-timestamp 的 `[:2000]` 口径）。
# 不用「首个注释块」定位：`XX_portfolio.md` 第 4 行就有行内注释 `<!-- … -->`，
# 按注释块切会把真标记切到块外 ⇒ 假报「无标记」（本轮实测）。
FS_HEAD_CHARS = 2000
FS_CANONICAL_RE = re.compile(r"版式唯一定义源[：:]\s*`([^`\n]+\.md)`")
# 落盘名声明行。**该行只准出现落盘名** —— 行内任何 `.md` 引用都会被一并提取，
# 说明性文字须另起一行（本轮实测：薄壳 02/03 的注意事项里写了模板名 ⇒ 被误提取成落盘名）。
FS_DECL_RE = re.compile(r"^- \*\*落盘名（闸门映射源 · 唯一登记处）\*\*：(.+)$", re.MULTILINE)
# 落盘名形态 —— 依据 `mode_d` 「落盘命名规则（v2.18.0 定论）」：产物**一律数字前缀**，
# `XX_*` 只是**模板文件名**（模板跨 Pack 复用）。故声明行里的非数字前缀名 = 声明错误。
FS_OUTPUT_NAME_RE = re.compile(r"^\d{2}[a-z]?_[^/]*\.md$")
# 落盘名真源 = `mode_d` §Pack A–D 清单。定位串必须成对出现在真源里，
# 否则真源不可达（**fail-loud**：静默取空集会让 ③ 与 ghost-file-ref 的豁免一并失效）。
MODE_D_REL = Path("references") / "mode_d_job_application.md"
PACK_SECTION_START = "### Pack A:"
PACK_SECTION_END = "### Portfolio Selection"
# 旧代际豁免面 —— **规则式，不列目录名**：
# 投递实例的目录名含真实公司名（PII），枚举进脚本会随发布包外泄（发布 SOP 的 PII 全扫会命中）。
# 判据 = 目录名前缀的 8 位日期 < 闸门生效日 ⇒ 旧版式 / 旧命名代际，豁免。
# ⚠️ 该日期**只允许前移**（收缩豁免面），不得后移。
RESUME_OUTPUT_GATE_FROM = "20260923"
_PACK_OUTPUT_NAMES_CACHE = {}


# 只认「**<字段名>** | **<数值>**」表格形态；字段名须含「年限」二字，
# 不硬编码具体名称 ⇒ 与用户侧受控块的命名解耦，改字段名不影响本闸门。
TENURE_ROW_RE = re.compile(
    r"\|\s*\*\*[^*\n]*年限\*\*\s*\|\s*\*\*([^*|]+)\*\*"
)


CAP_TOOL_RE = re.compile(r"[（(]([^）)]{1,40})[）)]")


def _capability_tool_findings(body: str, where: str, sg_text: str, require_trace: bool = True):
    """核心能力行「工具附注」合规检查（v2.37.0）。

    规则真源 = mode_d §Capability Mapping + QA-5；本函数只做**可机检的那部分**：
      ① 工具附注 <= 2 处；② 每处括号内只允许 1 个工具；③ 工具须在 04_skill_graph 有条目；
      ④ 有附注须有 `<!-- tool-slot: ... -->` 留痕。

    ⚠️ **判据边界**：核心能力括号里也可能是**范围枚举**
    （例：`范围A / 范围B / 范围C`、`职能A/职能B`）—— 这类中文并列枚举不是工具。二者只能靠**形态**区分：
    工具名多为**英文/技术 token**（形如 `<ToolA>` / `<ToolB>`），
    而枚举多为中文职能词。故本函数**只对「英文样 token」做工具判定**；纯中文括号
    **整体 skip**（中文工具名无法与职能词机检区分 ⇒ 交人工 QA-5）。
    首跑若不做此收窄，会把历史产物全判违规（早期验证曾出现多条假阳性）。

    解析不到「核心能力」节 => 返回空 = skip，不报。
    """
    m = re.search(r"^##\s*核心能力\s*$(.*?)(?=^##\s|\Z)", body, re.S | re.M)
    if not m:
        return []
    line = ""
    for l in m.group(1).split("\n"):
        if l.strip():
            line = l.strip()
            break
    if not line:
        return []

    EN_TOKEN_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+#._\- ]*$")
    out, slots = [], 0
    for raw in CAP_TOOL_RE.findall(line):
        toks = [t.strip() for t in re.split(r"[/、,，]", raw) if t.strip()]
        en = [t for t in toks if EN_TOKEN_RE.match(t)]
        if not en:
            continue                      # 纯中文 => 范围枚举 / 中文工具名 => 不机检
        slots += 1
        if len(en) > 1:
            out.append((where, "附注「%s」含并列多个工具 => 括号内只允许 1 个" % " / ".join(en)))
        for t in en:
            if t not in sg_text:
                out.append((where, "附注工具「%s」在 04_skill_graph 无独立条目 => 无证据工具，禁附" % t))
    if slots > 2:
        out.append((where, "核心能力工具附注 %d 处 > 上限 2 处（v2.37.0）" % slots))
    if require_trace and slots and "tool-slot" not in body:
        out.append((where, "有工具附注但缺 `<!-- tool-slot: ... -->` 判定留痕（不附也要写）"))
    return out


def _tenure_allow_values(base: Path):
    """从 `02_timeline.md` 的「年限口径」受控块解析**允许的年限数值集合**（v2.35.0）。

    为什么要解析而不是写死：真源是会变的 —— 受控值可能由**单值扩为多值**
    （按渠道 / 维度分别取值），若本脚本继续硬编码一个值，真源一改就产生**假阳性**，
    并反过来逼生成端写出与真源相反的字段（历史实例曾按渠道取值表命中误报）。
    返回 (数值集合, 原值列表)；解析失败 / 文件缺失 ⇒ (set(), [])，调用方据此 **skip 不报**。
    """
    f = base / "02_timeline.md"
    if not f.is_file():
        return set(), []
    try:
        txt = f.read_text(encoding="utf-8")
    except Exception:
        return set(), []
    vals = [m.group(1).strip() for m in TENURE_ROW_RE.finditer(txt)]
    nums = set()
    for v in vals:
        m = re.search(r"\d+(?:\.\d+)?", v)
        if m:
            nums.add(float(m.group(0)))
    return nums, vals


def _pack_output_names(skill_dir: Path):
    """`mode_d` §Pack A–D 清单里的「落盘名」集合 —— **唯一定义源**，禁在本脚本另抄一份。

    返回 None = 真源不可达（**区别于空集**：空集是合法的「一个都没声明」，
    而 None 表示抽取失败，须 fail-loud —— 否则本函数会被当成「豁免一切」）。
    """
    key = str(skill_dir)
    if key in _PACK_OUTPUT_NAMES_CACHE:
        return _PACK_OUTPUT_NAMES_CACHE[key]
    out = None
    src = skill_dir / MODE_D_REL
    if src.is_file():
        try:
            text = src.read_text(encoding="utf-8")
        except Exception:
            text = ""
        i, j = text.find(PACK_SECTION_START), text.find(PACK_SECTION_END)
        if i >= 0 and j > i:
            out = frozenset(
                n for n in re.findall(r"`([^`\n]+\.md)`", text[i:j]) if "/" not in n
            )
    _PACK_OUTPUT_NAMES_CACHE[key] = out
    return out


def _norm_h2_set(body: str) -> set:
    """H2 标题集合（归一化：去尾部 `（…）` —— 模板里可能有「（v2.1.2 新增）」版本后缀）。"""
    out = set()
    for ln in body.split("\n"):
        if ln.startswith("## "):
            out.add(ln[3:].strip().split("（")[0].split("(")[0].strip())
    return out


# ---- （v2.26.0）· 必备集须尊重模板标注 ----
# 缺口：④「产物 ⊇ 真源」原先做**纯字面集合比较**，把模板 H2 的**占位符**与**可选标注**
# 一并按必备字面量处理 ⇒ 两类**永久假报**（都不是「产物写错」）：
#   ① 占位符：`05_answer_cards` / `06_gap_analysis` / `09_portfolio_book` 的三个标题天然含
#      `{{…}}` / `{…}` / `[…]` ⇒ **任何实例都不可能命中**（实测 3 处：<公司甲> 05/06 + <公司乙> 05）；
#   ② 条件必填：`04 §10 英文面试准备` 标题自证「**条件必填**（JD 明确要求英语工作语言时）」
#      却被当必备 ⇒ **非英语岗实例必挂**（<公司甲> 04 实测）。
# 修法：必填侧按模板标注归一 —— 占位段转 `.*`（模式匹配）；含 `条件必填` / `可选` 整条剔除。
# `_norm_h2_set` **原语义不动**（②③ 两条子规则沿用字面集合比较 ⇒ 零回归面）。
# 注：`{{…}}` 段可能被「去尾部 `（…）`」截断（如 `Q1. {{第一个问题（通常为自我介绍）}}`），
#     故占位正则须容忍**未闭合**的 `{{`（`\{\{[^{}]*$`）—— 否则截断后判成字面量，假报依旧。
FS_H2_PLACEHOLDER_RE = re.compile(r"\{\{.*?\}\}|\{\{[^{}]*$|\{[^{}\n]*\}|\[[^\[\]\n]*\]")
FS_H2_OPTIONAL_MARKS = ("条件必填", "可选")


def _h2_requirements(text: str):
    """模板正文 → [(原样标题, 归一化标题)]。**行内含可选标注的标题整条剔除**。"""
    out = []
    for ln in text.split("\n"):
        if not ln.startswith("## "):
            continue
        raw = ln[3:].strip()
        if any(mk in ln for mk in FS_H2_OPTIONAL_MARKS):
            continue
        out.append((raw, raw.split("（")[0].split("(")[0].strip()))
    return out


def _h2_pattern(head: str):
    """归一化标题 → 正则（占位段 `.*`，字面段转义）。**无占位 ⇒ None**（按字面量比）。"""
    parts = FS_H2_PLACEHOLDER_RE.split(head)
    if len(parts) == 1:
        return None
    return re.compile(".*".join(re.escape(p) for p in parts))


def _h2_missing(req_src: str, art_body: str) -> list:
    """产物缺哪些真源 H2：字面量按集合成员；含占位段的按**模式匹配 ≥1**。

    返回**人可读**缺失项（含占位段的回显模板原样，便于定位）。
    """
    have = _norm_h2_set(art_body)
    missing = []
    for raw, head in _h2_requirements(req_src):
        pat = _h2_pattern(head)
        if pat is None:
            if head not in have:
                missing.append(head)
        elif not any(pat.fullmatch(h) for h in have):
            missing.append(raw)
    return missing


def _portfolio_required_segments(text: str) -> set:
    """模板 XX_portfolio.md 的必备 H2 集合：**节内注释标注「可替换」的节不计入**。"""
    required = set()
    cur, body = None, []

    def _flush():
        if cur is not None and PF_REPLACEABLE_MARK not in "\n".join(body):
            required.add(cur)

    for ln in text.split("\n"):
        if ln.startswith("## "):
            _flush()
            cur = ln[3:].strip().split("（")[0].split("(")[0].strip()
            body = []
        else:
            body.append(ln)
    _flush()
    return required


def _parse_tracker_rows(path: Path):
    """解析投递追踪表三列。返回行 dict 列表；**无三列（旧实例）返回 None**（调用方 skip）。"""
    lines = path.read_text(encoding="utf-8").split("\n")
    header = None
    for ln in lines:
        if ln.startswith("|") and "Company" in ln and "Track" in ln:
            header = [c.strip() for c in ln.strip().strip("|").split("|")]
            break
    if header is None:
        return None
    need = ("Track", "Match", "Outcome")
    if not all(any(n in h for h in header) for n in need):
        return None
    idx = {n: next(i for i, h in enumerate(header) if n in h) for n in need}
    ci = next((i for i, h in enumerate(header) if h == "Company"), None)
    ri = next((i for i, h in enumerate(header) if h == "Role"), None)
    pi = next((i for i, h in enumerate(header) if h == "Pack"), None)
    rows = []
    for ln in lines:
        if not ln.startswith("|"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) != len(header):
            continue
        if set(cells[idx["Track"]]) <= set("-: "):
            continue                      # 分隔行
        if cells[idx["Track"]] == "Track":
            continue                      # 表头
        rows.append({
            "company": cells[ci] if ci is not None else "",
            "role": cells[ri] if ri is not None else "",
            "pack": cells[pi] if pi is not None else "",
            "track": cells[idx["Track"]].strip("`"),
            "match": cells[idx["Match"]],
            "outcome": cells[idx["Outcome"]],
        })
    return rows


def _report01_meta(rep: Path):
    """从 01 报告取 (Track, Match)：Track 读「报告元信息表」，Match 读 §3.1。取不到返回 None。"""
    try:
        txt = rep.read_text(encoding="utf-8")
    except Exception:
        return None, None
    mt = re.search(r"^\|\s*\*\*Track（职业赛道）\*\*\s*\|\s*`([a-z_]+|none)`", txt, re.M)
    track = mt.group(1) if mt else None
    match = None
    m3 = re.search(r"^###\s*3\.1\s*Match Summary(.*?)(?=^###|\Z)", txt, re.M | re.S)
    if m3:
        mm = re.search(r"Overall Match Score[^|]*\|\s*\*\*(\d{1,3})%", m3.group(1))
        if mm:
            match = mm.group(1)
    return track, match


def _track_conf_cell(body: str):
    """解析赛道文件的 `Track Confidence` 行 → (cell, e, r, k) 或 None（不可解析）。

    写法容差（实测三种变体都要认）：
      `| **Track Confidence（综合置信度）** | **<N>** | <a>×40% + <b>×35% + <c>×25% = <N> |`
      `| **Track Confidence（综合置信度）** | **<N>** | **<a>**×40% + <b>×35% + <c>×25% = <R> → **<N>** |`
    ⇒ cell 取第 2 列；三分量按 `×40%` / `×35%` / `×25%` 分别抓（允许 `**` 包裹）；
      结果以第 2 列为准（分解式里的 `→ N` 只作旁证，不参与判定）。
    """
    m = re.search(
        r"^\|\s*\*\*Track Confidence（综合置信度）\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*(.+?)\s*\|\s*$",
        body, re.M)
    if not m:
        return None
    cell = int(m.group(1))
    formula = m.group(2)
    parts = {}
    for pct, key in ((40, "e"), (35, "r"), (25, "k")):
        mm = re.search(r"(\d+)\s*\*{0,2}\s*[×x*]\s*%d%%" % pct, formula)
        if not mm:
            return (cell, None, None, None)   # cell 有、分解式不可解析 ⇒ 上层 skip
        parts[key] = int(mm.group(1))
    return (cell, parts["e"], parts["r"], parts["k"])


def _portfolio_index_states(text: str):
    """解析「案例总览」表的状态列 → [(文件名, 状态原文)]（仅取能定位到状态列的表格）。"""
    rows, hdr = [], None
    for ln in text.split("\n"):
        if not ln.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in ln.replace("\\|", "\x00").strip().strip("|").split("|")]
        cells = [c.replace("\x00", "|") for c in cells]
        norm = [c.strip("*` ") for c in cells]
        if norm and all(re.fullmatch(r":?-{2,}:?", c) for c in norm if c):
            continue
        if hdr is None:
            if "状态" in norm and "kind" in norm:
                hdr = {c: i for i, c in enumerate(norm)}
            continue
        si = hdr.get("状态", -1)
        if not (0 <= si < len(cells)):
            continue
        for m in PF_INDEX_LINK_RE.finditer(ln):
            rows.append((m.group(1).strip(), cells[si]))
    return rows


def _parse_portfolio_index(text: str, po_dir: Path):
    """解析 README 的「案例总览」表 -> ({文件名: (kind, variant)}, [悬空文件名])。"""
    index, dangling = {}, []
    hdr = None
    for ln in text.split("\n"):
        if not ln.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in ln.replace("\\|", "\x00").strip().strip("|").split("|")]
        cells = [c.replace("\x00", "|") for c in cells]
        norm = [c.strip("*` ") for c in cells]
        if norm and all(re.fullmatch(r":?-{2,}:?", c) for c in norm if c):
            continue
        if hdr is None:
            if any(c == "kind" for c in norm):
                hdr = {c: i for i, c in enumerate(norm)}
            continue
        ki = hdr.get("kind", -1)
        vi = hdr.get("Variant", -1)
        kind = (cells[ki].strip().strip("*` ") if 0 <= ki < len(cells) else "") or "case"
        variant = cells[vi].strip().strip("*` ") if 0 <= vi < len(cells) else ""
        for m in PF_INDEX_LINK_RE.finditer(ln):
            name = m.group(1).strip()
            if (po_dir / name).is_file():
                index[name] = (kind.lower(), variant)
            elif name not in dangling:
                dangling.append(name)
    return index, dangling


def _domain_to_filename(domain_value: str) -> str:
    """Domain 值 → `{domain_name}`（受控命名，唯一定义源 = Mode A Step 9.6）。

    规则：取英文部分（首个 `（` 之前）→ 移除 `&` → 转小写 → 连续空白折叠为 `_` → 去首尾 `_`。
    """
    en = domain_value.split("（")[0].replace("&", " ")
    return re.sub(r"\s+", "_", en.strip().lower()).strip("_")


def _extract_overview_domains(body: str):
    """`04_skill_graph.md` 的「Domain 分布总览」表数据行 —— Domain 的**唯一取值源**。"""
    out, started = [], False
    for ln in body.split("\n"):
        if SS_OVERVIEW_HEAD_RE.match(ln):
            started = True
            continue
        if not started:
            continue
        if ln.startswith("## "):
            break
        m = SS_OVERVIEW_ROW_RE.match(ln)
        if m:
            out.append(m.group(1).strip())
    return out


def _extract_layer2_names(body: str) -> set:
    """Layer 2 条目名 = `## Layer 2` 段落内，每条定位在 `—` / `（` 之前的英文主名。

    边界（诚实的范围）：只取 Layer 2 段内、非注释 / 非表格 / 非加粗小标题的行；
    模板占位（以 `[` 开头）不计入。
    """
    names = set()
    in_l2 = False
    in_comment = False
    for raw in body.split("\n"):
        s = raw.strip()
        if in_comment:
            if "-->" in s:
                in_comment = False
            continue
        if s.startswith("<!--"):
            if "-->" not in s:
                in_comment = True
            continue
        if s.startswith("## "):
            in_l2 = s.startswith("## Layer 2")
            continue
        if not in_l2 or not s:
            continue
        if s.startswith(("-->", "**", ">", "|", "- [")):
            continue
        if s.startswith("- "):
            s = s[2:]
        name = re.split(r"\s*[—（(]", s)[0].strip().strip("`*")
        if name and not name.startswith("[") and len(name) < 60:
            names.add(name)
    return names


PART_TOP_RE = re.compile(r"^##\s*Part\s+(\d+)\b", re.MULTILINE)
PART_SUB_RE = re.compile(r"^###\s*(\d+)\.(\d+)\b", re.MULTILINE)


def _is_rule_provenance(line: str) -> bool:
    """溯源注记（「（v2.7 合并 R02+R03）」「原 R04 + R08」）记录的是历史编号，跳过。"""
    return "合并" in line or re.search(r"原\s*R", line) is not None


def _ghost_ref_exists(ref: str, base: Path, declared, own_dir: Path | None = None) -> bool:
    """判断一条路径形态引用是否「有真实落点」。

    ⚠️ **解析基准随扫描域变化**（v2.33.0 · `` / ``）—— 本函数被三类文件复用：
      - **career-dna 根文件**（`own_dir=None`）：按 career-dna 根解析 = 历史行为，**最严**；
      - **`references/**`**（`own_dir` = 文件自身目录）：该目录内文档互相引用写的是
        裸文件名（`online_profile_generation.md`）⇒ **自身目录优先**。 实测：
        扩面后多数失败属「基准不对」而非引用错；
      - **`10_career_tracks/`**（`own_dir` = 该目录）：跨目录写 `../03_projects.md`，
        由 `Path` 拼接自然解析，不需特殊规则。

    `{...}` 变量段**不用通配匹配** —— 通配会把 `{track}_strategy.md` 误认成
    「`13_interview_narrative_strategy.md` 存在」（后者确实以 `_strategy.md` 结尾），
    从而把幽灵引用洗白。改为按域分级：
      - **career-dna 根**：变量化引用必须带目录（如 `10_career_tracks/{track}.md`），
        且该目录在 career-dna/ 下真实存在；不带目录的变量化引用一律视为可疑；
      - **非根域**（`references/` / `10_career_tracks/`）：变量化写法是「给人看的占位说明」
        （`{name}.md` / `<实例文档>.md` / `{Company}_{Role}.md`），不指向具体落点 ⇒ 放行。
        ⚠️ 放行**只放宽「占位形态」**，字面路径引用照旧逐条验真（成对验证见 ``）。
    """
    if ref in GHOST_REF_WHITELIST or ref in JD_OUTPUT_NAMES or ref in declared:
        return True
    # 单次投递产物的「按 Pack 顺位落盘名」（`02_transition_resume_cn.md` 等）——
    # 真源 = `mode_d` §Pack A–D 清单，**运行期动态提取**。
    # 为什么不写进 GHOST_REF_WHITELIST：白名单是**静态**声明，而这些名字随 Pack 结构演进；
    # 抄一份进脚本 = 造第二定义源（且与本 skill 的版本链无关）。
    if ref in (_pack_output_names(Path(__file__).resolve().parent.parent) or ()):
        return True
    # 派生落盘名：`XX_final.md` 由 `XX.md` 净化派生（产物名，非 skill 文件）
    if ref.endswith(GHOST_FINAL_SUFFIX):
        if _ghost_ref_exists(
            ref[: -len(GHOST_FINAL_SUFFIX)] + ".md", base, declared, own_dir
        ):
            return True
    # 「编号二选一」写法 `07/08_boss_greeting.md` ⇒ 取后半（`08_boss_greeting.md`）再判
    if GHOST_ALT_NO_RE.match(ref) and _ghost_ref_exists(
        ref.split("/", 1)[1], base, declared, own_dir
    ):
        return True
    if any(ref.startswith(p) for p in GHOST_SKIP_PREFIXES) or "://" in ref:
        return True
    rel = ref[2:] if ref.startswith("./") else ref
    if rel.startswith("career-dna/"):
        rel = rel[len("career-dna/") :]
    if any(t in rel for t in ("{", "}", "*", "<", ">")):
        if own_dir is not None:          # 非根域：占位说明，放行（域分级 · 拍板「甲」）
            return True
        parent = rel.rsplit("/", 1)[0] if "/" in rel else ""
        return bool(parent) and (base / parent).is_dir()
    # 字面路径：按 career-dna 根 → 文件自身目录 → skill 根 依次尝试
    bases = [base] + ([own_dir] if own_dir is not None else [])
    bases.append(Path(__file__).resolve().parent.parent)
    return any((b / rel).exists() for b in bases)



def _count_track_entries(section_lines) -> int:
    """统计一个 Position Constraint 段内的「赛道条目」数。

    兼容两种实际并存的书写格式：
      - 多行式：`**[Track A]**:` 独占一行，随后若干行 `定位: / 禁止: / 推荐:`
      - 单行式：`**游戏技术 PM**：定位: … / 禁止: … / 推荐: …`
    只计赛道条目标签行，不计段标题、注释行与字段行。
    """
    count = 0
    for idx, line in enumerate(section_lines):
        if line.lstrip().startswith("<!--"):
            continue
        m = BOLD_LABEL_RE.match(line)
        if not m:
            continue
        label = m.group("label").strip()
        if label.startswith("[") and label.endswith("]"):
            label = label[1:-1].strip()
        if not label or FIELD_LABEL_RE.match(label):
            continue
        rest = m.group("rest")
        if FIELD_LABEL_RE.match(rest):      # 单行式：标签后直接跟「定位:」
            count += 1
            continue
        if FIELD_ONLY_RE.match(rest):       # 多行式：标签独占行 → 向后 3 行内须有「定位」
            ahead = section_lines[idx + 1 : idx + 4]
            if any(FIELD_LABEL_RE.match(x) for x in ahead):
                count += 1
    return count


def _report01_part_refs(line: str):
    """抽出「01 目标 + 邻接 Part N」的落点引用（返回 re.Match 列表）。

    邻接规则见 PART_REF_GAP_RE / PART_REF_GAP_MAX 的常量注释：
    同一 01 目标之后**紧跟**（间隔只含标记符）的第一个 `Part N` 才算该目标的落点。
    """
    out = []
    for target in REPORT01_TARGET_RE.finditer(line):
        start = target.end()
        for m in PART_REF_RE.finditer(line, start):
            gap = line[start : m.start()]
            if len(gap) <= PART_REF_GAP_MAX and PART_REF_GAP_RE.match(gap):
                out.append(m)
            break
    return out


def find_manifest() -> Path:
    """定位 career_dna_manifest.json（Career DNA 文件清单唯一定义源）。"""
    script_dir = Path(__file__).resolve().parent
    candidates = (script_dir.parent / MANIFEST_REL, script_dir / MANIFEST_REL)
    for candidate in candidates:
        if candidate.exists():
            return candidate
    tried = "\n".join(f"           {c}" for c in candidates)
    raise SystemExit(
        "❌ 找不到 career_dna_manifest.json（Career DNA 文件清单唯一定义源）。\n"
        f"   已尝试:\n{tried}\n"
        "   请确认本脚本位于 skill 的 scripts/ 目录内，且 assets/ 未被删除。"
    )


def normalize_line(line: str) -> str:
    """归一化一行，用于跨文件重复检测（去掉引用符/列表符/强调符与所有空白）。"""
    s = line.strip()
    s = re.sub(r"^[>\-*+\d\.\)\s]+", "", s)
    s = s.replace("*", "").replace("`", "").replace("_", "")
    s = re.sub(r"\s+", "", s)
    return s


def collect_long_lines(path: Path):
    """收集单个文件中的长段落行：(归一化文本, 原始行号, 原文预览)。"""
    out = []
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return out
    for lineno, raw in enumerate(text.split("\n"), 1):
        stripped = raw.strip()
        if not stripped or stripped.startswith("|"):  # 跳过空行与表格行
            continue
        if stripped.startswith("<!--") or stripped.startswith("-->"):
            continue
        norm = normalize_line(stripped)
        if len(norm) >= DUPLICATE_MIN_CHARS:
            out.append((norm, lineno, stripped[:70]))
    return out


# ---- P2 pdf-glyph-coverage 相关（v2.23.1 · PDF 静默丢字） ----
# 起因：合册 PDF 由 reportlab **直接绘制**（`html_to_pdf`），而 reportlab **无字体回退** ——
# 字符不在字体 cmap 里 ⇒ 画不出、不报错、文本层不留痕。用户看到的「符号丢失」即此。
# 两层机制 + 本闸门的分工：
#   ㊁ 主机制 = **字体本身覆盖**（`scripts/build_cn_font.py` 重子集补齐字形，补到 9,313 码位）
#   ㊀ 兜底   = **降级表**（`export_resume.py` 的 `_ARROW_FALLBACK`，覆盖「连补字体也补不出」的字符）
#   本闸门   = 二者的**共同护栏**：① 字体是否仍覆盖必保字形清单（防字体被替换 / 构建回归）
#                                ② 会被渲染的文本里是否出现「字体没有 ∧ 降级表也没有」的字符
# ⚠️ 本闸门**不 import** fontTools / export_resume：
#    fontTools 在 `python3 -S -E`（本脚本的常规调用式）下不可用；export_resume 依赖 reportlab。
#    ⇒ 字体码位用**纯标准库**解析 TTF cmap；降级表 / 必保清单用 ast 从**源码**取字面量。
GLYPH_FONT_REL = Path("assets") / "fonts" / "NotoSansSC-Regular.ttf"
GLYPH_RENDERER_REL = Path("scripts") / "export_resume.py"
GLYPH_FONT_BUILDER_REL = Path("scripts") / "build_cn_font.py"
# 「会被渲染器绘制的文本源」= 案例库 + 单次投递产物 + 合册成品（相对 career-dna 同级 = 工作区根）
GLYPH_SCAN_GLOBS = (
    (Path("portfolio-outputs"), "*.md"),
    (Path("resume-outputs"), "**/*.md"),
    (Path("deliverables"), "*.md"),
)
# 索引 / 模板种子 —— 非渲染内容，跳过
GLYPH_SKIP_NAMES = frozenset({"readme.md", "game_experience_template.md"})
# 豁免类别（**丢失不改变语义** 或 **本就不可见**）—— 只留「真·不可见」：
#   Cf 格式符｜Mn·Me 组合符（含变体选择符 U+FE0F —— `⚠️` 的第二个码位）｜Zl·Zp·Zs 分隔符
#     ⇒ 不可见字符，**无字形需求**（reportlab 丢掉它们不产生任何视觉差）
# ⚠️ **v2.24.0起 `So` 已移出豁免** —— 收窄前 `⭐`（U+2B50）被「装饰类」吞掉 ⇒
#     **静默丢字且无人知**。现在按「渲染器是否兜底」分流：符号类 ⇒ 渲染器已**按类降级**（有损但不丢字）
#     ⇒ 报 `pdf-glyph-degraded`（提示改用文字）；非符号类 ⇒ 仍会**静默丢字** ⇒ 报 `pdf-glyph-coverage`（真缺陷）。
# ⚠️ 判定顺序：**先**判 U+FFFD —— 它同样是 `So`，若先走豁免会被静默吞掉（真缺陷被豁免掩盖）。
GLYPH_EXEMPT_CATS = frozenset({"Cf", "Mn", "Me", "Zl", "Zp", "Zs"})
# 渲染器 `export_resume.py:_generic_glyph_fallback` 的按类兜底覆盖集（须与 `_GLYPH_SYMBOL_CATS` 对齐）。
# 落进本集 ⇒ 「有损降级、不丢字」；落不进本集 ⇒ 「真丢字」。
GLYPH_GENERIC_FALLBACK_CATS = frozenset({"So", "Sm", "Sk", "Sc"})
GLYPH_INVISIBLE_OK = frozenset("\t\n\r\x0b\x0c")
GLYPH_CORRUPT_CP = 0xFFFD


def _font_cmap(path: Path):
    """纯标准库解析 TTF cmap（format 4 / 6 / 12）→ set[int]；失败 → None。

    ⚠️ 刻意**不用 fontTools**：本脚本常在 `python3 -S -E` 下运行（`-S` 不加载 site-packages）。
    返回 None（字体缺失 / 解析失败）⇒ 调用方**跳过本闸门**，不制造假警报。
    """
    try:
        data = path.read_bytes()
        num = struct.unpack_from(">H", data, 4)[0]
        tables = {}
        for i in range(num):
            off = 12 + 16 * i
            tables[data[off:off + 4].decode("latin-1")] = struct.unpack_from(">II", data, off + 8)
        cm = tables["cmap"][0]
        cps = set()
        for i in range(struct.unpack_from(">H", data, cm + 2)[0]):
            _p, _e, sub_off = struct.unpack_from(">HHI", data, cm + 4 + 8 * i)
            sub = cm + sub_off
            fmt = struct.unpack_from(">H", data, sub)[0]
            if fmt == 4:
                segx2 = struct.unpack_from(">H", data, sub + 6)[0]
                seg = segx2 // 2
                ends = struct.unpack_from(">%dH" % seg, data, sub + 14)
                starts = struct.unpack_from(">%dH" % seg, data, sub + 16 + segx2)
                deltas = struct.unpack_from(">%dh" % seg, data, sub + 16 + 2 * segx2)
                ro_pos = sub + 16 + 3 * segx2
                roffs = struct.unpack_from(">%dH" % seg, data, ro_pos)
                for j in range(seg):
                    if starts[j] == 0xFFFF:
                        continue
                    for c in range(starts[j], ends[j] + 1):
                        if roffs[j]:
                            gi = ro_pos + 2 * j + roffs[j] + 2 * (c - starts[j])
                            if gi + 2 > len(data):
                                continue
                            g = struct.unpack_from(">H", data, gi)[0]
                            if g:
                                g = (g + deltas[j]) & 0xFFFF
                        else:
                            g = (c + deltas[j]) & 0xFFFF
                        if g:                       # glyph 0 = .notdef ⇒ 无字形
                            cps.add(c)
            elif fmt == 12:
                for k in range(struct.unpack_from(">I", data, sub + 12)[0]):
                    s, e, _g = struct.unpack_from(">III", data, sub + 16 + 12 * k)
                    cps.update(range(s, e + 1))
            elif fmt == 6:
                first, cnt = struct.unpack_from(">HH", data, sub + 6)
                cps.update(range(first, first + cnt))
        return cps or None
    except Exception:
        return None


def _source_literal(path: Path, name: str):
    """从另一脚本的**源码**取顶层字面量赋值（ast，不 import —— 依赖 / 副作用隔离）。

    用途：① `_ARROW_FALLBACK`（降级表）② `CHECKLIST`（必保字形）。
    真源留在各自脚本里 ⇒ 改一处即生效，**禁在闸门内另写一份**。
    """
    try:
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.Assign):
                for t in node.targets:
                    if isinstance(t, ast.Name) and t.id == name:
                        return ast.literal_eval(node.value)
    except Exception:
        pass
    return None


# ---- P2: 投递定稿形态契约（final-shape-contract · v2.40.2） ----
# 真源 = mode_d Step 9.5「L3 投递形态收敛」。working / final 两层契约不可混用；
# 此前产物侧只扫 {JD}/*.md（working 恒合规）⇒ deliverables/ 的 final 形态零校验，
# 曾连续 3 包把 working 的 8 节 / 标题定位 / 长核心能力带进投递版仍静默通过。
FINAL_SHAPE_GATE_FROM = "20261109"          # 旧代际豁免；豁免面只允许收缩
_FINAL_META_SECTIONS = ("基本信息", "求职意向")
# v2.41.0 技能节数字复述（短语级）——
#   问题：`k105` 的受检对是「项目经历 × 工作经历」且用**整条相似度 ≥ 0.60**
#   ⇒ ① 技能节根本不在受检对里；② 「N+ 单位」这类**短语级同值**在整条
#   相似度下必然 < 0.60 ⇒ 照漏。`final-shape-contract` 原只查核心能力节 ⇒ 同样不覆盖。
#   判据（短语级集合比对，比整条相似度贴合）：
#     · 比对对象 = 技能节 × 工作经历（同值即「复述」）
#     · 只看**成果指标型**数字：数值 ≥ 10 或带 `+` / `%`
#       ⇒ 排除「3 个」「2 类」这类小数字在不同节**偶然同值**（实测语料 0 例偶合）
#     · 年份形态（19xx / 20xx）不计入（证书名 / 时间区间）
#   实测（9 个受检包）：命中 3 处，**全部为真复述**，零偶合。
_SKILL_SEC_NAMES = ("技能与认证", "技能", "技术栈", "工具与技能")
_SKILL_NUM_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*(\+?)\s*(%|％|万|亿|条|次|人|项|倍|家|年|个|台|单|模块|款|支|套|类|种|份|轮|期|组|人天|人月|天|周|月)")
_SKILL_YEAR_RE = re.compile(r"^(?:19|20)\d{2}(?:\.\d{1,2})?$")


def _skill_number_phrases(body: str):
    """抽取「成果指标型」数字短语（已归一：去空格 / 去括注 / 统一 + 号）。"""
    out = []
    for num, plus, unit in _SKILL_NUM_RE.findall(body):
        try:
            f = float(num)
        except ValueError:
            continue
        if not (f >= 10 or plus or unit in ("%", "％")):
            continue                       # 小数字 = 偶合风险 ⇒ 不判
        v = re.sub(r"\s+", "", f"{num}{plus}{unit}")
        if _SKILL_YEAR_RE.match(v):
            continue                       # 年份 / 证书名 ⇒ 不算复述
        out.append(v)
    return out
_FINAL_REQUIRED_SECTIONS = ("职业定位", "核心能力", "工作经历", "教育背景")


def _final_shape_findings(base):
    """扫描 resume-outputs/{JD}/deliverables/02*_final.md 的投递形态，返回 findings。"""
    out_root = base.parent / "resume-outputs"
    if not out_root.is_dir():
        return []
    bad = []
    for jd in sorted(q for q in out_root.iterdir() if q.is_dir()):
        date = jd.name[:8]
        if not date.isdigit() or date < FINAL_SHAPE_GATE_FROM:
            continue
        for f in sorted((jd / "deliverables").glob("02*_final.md")):
            try:
                text = f.read_text(encoding="utf-8")
            except Exception:
                continue
            lines = text.splitlines()
            reasons = []
            title = lines[0] if lines else ""
            if not re.fullmatch(r"#\s*\[姓名\]\s*", title):
                reasons.append("首行须为 `# [姓名]`（禁岗位 / 方向定位短语）")
            h2 = re.findall(r"^##\s+(.+?)\s*$", text, re.M)
            for sec in _FINAL_META_SECTIONS:
                if sec in h2:
                    reasons.append(f"## {sec} 应归并进 header 引用块")
            for sec in _FINAL_REQUIRED_SECTIONS:
                if sec not in h2:
                    reasons.append(f"缺必备节 ## {sec}")
            quotes = [l for l in lines if l.startswith(">")]
            if len(quotes) < 2 or not any("求职意向" in q for q in quotes):
                reasons.append("header 引用块缺意向行 / 联系方式行")
            m = re.search(r"^##\s+核心能力\s*$([\s\S]*?)(?=^##\s|\Z)", text, re.M)
            cap = m.group(1).strip() if m else ""
            nonempty = [l for l in cap.splitlines() if l.strip()]
            if len(nonempty) > 3:
                reasons.append(f"核心能力 {len(nonempty)} 行（允许 1-3 行）")
            if len(cap) > 200:
                reasons.append(f"核心能力 {len(cap)} 字（>200，疑似夹带证据 / 推理层）")
            if re.search(r"^\s*-\s|^\s*\*\*[^*]+\*\*\s*[：:]", cap, re.M):
                reasons.append("核心能力含 bullet / 「能力名：」展开式")
            if re.search(r"\d+\+?\s*[%％]|\d+\+?\s*(?:万|亿|条|次|人|项|倍|家|年|个|台|单)", cap):
                reasons.append("核心能力夹带量化证据（数字 + 量词/百分比）")
            if not any(sep in cap for sep in ("｜", "|")):
                reasons.append("核心能力缺 `｜` 分隔的能力词")
            # 工具名附注（v2.40.2 口径放宽 · 判据同 §Capability Mapping 乙案）：
            # 全节扫描（补 capability-tool-slot「只看首个非空行」的覆盖缺口）+ 04 条目校验。
            _en_tok = re.compile(r"^[A-Za-z][A-Za-z0-9+#._\- ]*$")
            _sg_p = base / "04_skill_graph.md"
            _sg = _sg_p.read_text(encoding="utf-8") if _sg_p.is_file() else ""
            _slots = 0
            for _raw in CAP_TOOL_RE.findall(cap):
                _toks = [x.strip() for x in re.split(r"[/、,，]", _raw) if x.strip()]
                _en = [x for x in _toks if _en_tok.match(x)]
                if not _en:
                    continue                      # 纯中文括号 = 范围枚举 => 不机检
                _slots += 1
                if len(_en) > 1:
                    reasons.append(f"工具附注「{_raw}」含并列多工具（每处仅 1 个）")
                for _t in _en:
                    if _sg and _t not in _sg:
                        reasons.append(f"工具「{_t}」在 04_skill_graph 无独立条目 => 禁附")
            if _slots > 2:
                reasons.append(f"工具附注 {_slots} 处（上限 2）")
            # v2.41.0 技能节数字复述（短语级）——
            #   技能节把工作经历已给出的**成果指标**再写一遍 = 复述（读者只读一遍就够）。
            #   判据：技能节 × 工作经历 的成果指标型数字短语**同值**交集非空。
            #   ⚠️ 只判「≥10 或带 +/%」的成果指标 ⇒ 排除小数字偶合（实测语料零偶合）。
            _skill_sec = next((s for s in _FINAL_REQUIRED_SECTIONS + _SKILL_SEC_NAMES
                                if s in h2 and s not in _FINAL_META_SECTIONS
                                and s not in ("职业定位", "核心能力", "工作经历", "教育背景")), None)
            if _skill_sec and "工作经历" in h2:
                _m_skill = re.search(rf"^##\s+{re.escape(_skill_sec)}\s*$([\s\S]*?)(?=^##\s|\Z)",
                                      text, re.M)
                _m_work = re.search(r"^##\s+工作经历\s*$([\s\S]*?)(?=^##\s|\Z)", text, re.M)
                if _m_skill and _m_work:
                    _sp = set(_skill_number_phrases(_m_skill.group(1)))
                    _wp = set(_skill_number_phrases(_m_work.group(1)))
                    _dup = sorted(_sp & _wp)
                    if _dup:
                        reasons.append(f"技能节数字复述工作经历：{'、'.join(_dup[:3])}")
            if reasons:
                bad.append((jd.name, f.name, "；".join(reasons[:4])))
    if not bad:
        return []
    pairs = " ｜ ".join(f"{j}/{n} → {r}" for j, n, r in bad[:3])
    return [("P2", "final-shape-contract", "deliverables/02*_final.md",
             f"{len(bad)} 处投递定稿形态不符（受检：目录前缀 ≥ {FINAL_SHAPE_GATE_FROM}）｜{pairs}"
             + (" …" if len(bad) > 3 else ""))]


def _track_subdomain_findings(base):
    """P2 track-subdomain-registry：轨内子域清单的**注册完整性**（v2.41.0）。

    判据（构造上零误报 —— 纯注册一致性，不含任何语义判断）：
      ① 正向：已贴赛道标签（Track ≠ none）的每个快照，必须在
         `10_career_tracks/README.md`「轨内子域清单」对应赛道行被登记过。
      ② 反向：清单里登记的快照名，必须存在于 `knowledge/role_snapshots/README.md`
         总表，且其 Track 与所在行一致。
      ③ 计数：清单「子域数」列声明值与该行实际列出的子域条目数（①②③…）一致。

    ⚠️ **不含**「Core Skills 重合度」判据 —— 该提案已被实测证伪（见调用处注释）。
    ⚠️ 缺文件（用户侧尚未建立该段 / 该清单）⇒ skip 不报。
    """
    tracks_readme = base / "10_career_tracks" / "README.md"
    rs_readme = base.parent / "knowledge" / "role_snapshots" / "README.md"
    if not tracks_readme.is_file() or not rs_readme.is_file():
        return []

    # ---- 读快照总表 → {code: track} ----
    snap2track = {}
    for line in rs_readme.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.split("|")]
        if len(cells) < 7:
            continue
        jd = cells[3].strip("*")
        if not re.fullmatch(r"\d+", jd):
            continue
        m = re.search(r"\[([^\]]+\.md)\]", cells[5])
        if not m:
            continue
        snap2track[m.group(1)[:-3]] = cells[2].strip("` ")

    # ---- 读轨内子域清单 → {track: set(code)} ----
    text = tracks_readme.read_text(encoding="utf-8")
    # ⚠️ 段起点必须用**行首 H2** 锚点 —— `text.find("## 轨内子域清单")` 会命中头部
    #    说明里的**行内引用**（`…新增「轨内子域清单」段…`）⇒ 取到错误位置（实测段长 2983
    #    而非 8231 ⇒ 表行全丢 ⇒ 18 处假报警）。
    # ⚠️ 锚点必须是**整行标题**（`^##\s+轨内子域清单` 后面接任意后缀）——
    #    真实标题带括号后缀（`## 轨内子域清单（Track 内子域 · 拆轨评估触发位 ）`）
    #    ⇒ 用 `\s*$` 会**静默跳过整段**（检查变成永不触发的死代码 —— 判据 ㊶）。
    # ⚠️ 另：`^##\s+` 会匹配到 `### ` 内部（`"### "` 含子串 `"## "`）⇒ 段尾必须用
    #    `^##\s+[^#]` 排除 H3（实测段长 2983 vs 8231）。
    m_start = re.search(r"^##\s+轨内子域清单", text, re.M)
    if not m_start:
        return []
    i = m_start.start()
    m_next = re.search(r"^##\s+[^#]", text[i + 3:], re.M)
    sec = text[i:i + 3 + m_next.start()] if m_next else text[i:]
    row_re = re.compile(r"^\|\s*`([a-z0-9_]+)`\s*\|(.*)$")
    code_re = re.compile(r"`([a-z0-9_]+)`")
    listed = {}
    declared = {}
    for line in sec.splitlines():
        m = row_re.match(line)
        if not m:
            continue
        track, body = m.group(1), m.group(2)
        cells = [c.strip() for c in line.split("|")]
        # ⚠️ 快照名**只从「子域清单」列取**（cells[3]）—— 整行扫描会把
        #    「证据可复用性 / 拆轨信号」列里的**赛道名**（如 `<赛道A>` 行的
        #    「本月刚由 `<赛道B>` 拆出」）误当快照名 ⇒ 假报警。
        # ⚠️ 保留**全部**登记名（不按总表过滤）—— 否则「清单登记了总表没有的名字」
        #    这一类反向问题会被过滤掉 ⇒ 检查形同虚设（实测漏报 1 类）。
        listed[track] = set(code_re.findall(cells[3])) if len(cells) > 3 else set()
        declared[track] = cells[2].replace("*", "")

    problems = []
    # ① 正向：已分类快照必须登记
    for code, track in sorted(snap2track.items()):
        if track == "none":
            continue                        # none 组归「新赛道候选」表
        if code not in listed.get(track, set()):
            problems.append(f"快照 `{code}`（{track}）未登记在轨内子域清单")
    # ② 反向：清单登记 vs 总表
    for track, codes in sorted(listed.items()):
        for c in sorted(codes):
            actual = snap2track.get(c)
            if actual is None:
                problems.append(f"清单 `{track}` 登记了 `{c}`，但快照总表无此条")
            elif actual != track:
                problems.append(f"清单 `{track}` 登记了 `{c}`，但总表 Track 为 `{actual}`")
    # ③ 计数：声明子域数 vs 实际条目数
    for track, decl in sorted(declared.items()):
        if not re.fullmatch(r"\d+", decl):
            continue                        # 「3 线 / 6 快照」这类复合值 ⇒ 不判
        body_line = next((ln for ln in sec.splitlines()
                          if ln.startswith(f"| `{track}` |")), "")
        actual = len(re.findall(r"[①②③④⑤⑥⑦⑧⑨⑩]", body_line))
        if actual and int(decl) != actual:
            problems.append(f"清单 `{track}` 声明子域数 {decl}，实际列出 {actual} 个")

    if not problems:
        return []
    return [("P2", "track-subdomain-registry", "10_career_tracks/README.md",
             f"轨内子域清单注册不完整（{len(problems)} 处）｜"
             + "；".join(problems[:4]) + (" …" if len(problems) > 4 else ""))]


def _theme_contrast_findings(base):
    """P2 theme-contrast：选定配色是否满足可读性门禁。

    受检 = `resume-outputs/*/deliverables/_render_meta.json` 的 `theme` 字段
    （v2.40.2 新增 · 由 `--theme-hex` / `--theme-preset` 渲染时落盘）。
    **无 `theme` 字段的历史包一律跳过**（不判红）—— 门禁只对「显式选过配色」的包生效。

    ⚠️ 对比度公式是标准 WCAG，与 `export_resume.py` 的实现**刻意各写一份**
    （两个脚本互 import 会造成耦合）；**改阈值必须两处同改**。
    """
    def _hex2rgb(h):
        h = str(h).strip().lstrip("#")
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        try:
            return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        except Exception:
            return None

    def _lum(rgb):
        def f(c):
            c /= 255
            return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
        r, g, b = (f(x) for x in rgb)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    def _ct(c1, c2):
        la, lb = _lum(c1), _lum(c2)
        hi, lo = max(la, lb), min(la, lb)
        return round((hi + 0.05) / (lo + 0.05), 2)

    white = (255, 255, 255)
    # (调色板变量, 对比对象, 阈值, 标签)  —— 对比对象为 None ⇒ 白字 on 该变量
    gates = [
        ("--text", white, 7.0, "正文 on 白底"),
        ("--accent", white, 4.5, "强调色 on 白底"),
        ("--shape-top-color", None, 7.0, "白字 on 顶层梯形"),
        ("--shape-base-color", None, 4.5, "白字 on 底层梯形"),
    ]
    out = []
    root = base.parent
    for rm in sorted(root.glob("resume-outputs/*/deliverables/_render_meta.json")):
        try:
            data = json.loads(rm.read_text(encoding="utf-8"))
        except Exception:
            continue
        th = data.get("theme")
        if not isinstance(th, dict):
            continue                                   # 历史包 / 未选配色 ⇒ 跳过
        pal = th.get("palette") or {}
        viol = []
        for var, other, thr, label in gates:
            rgb = _hex2rgb(pal.get(var, ""))
            if rgb is None:
                continue
            val = _ct(rgb, other) if other else _ct(white, rgb)
            if val < thr:
                viol.append(f"{label} {val} < {thr}")
        acc = _hex2rgb(pal.get("--accent", ""))
        if acc is not None:
            gv = _ct(acc, white)
            if gv < 3.0:
                viol.append(f"灰度可辨（强调色 vs 纸白） {gv} < 3.0")
        if viol:
            try:
                rel = rm.relative_to(root)
            except Exception:
                rel = rm
            out.append(("P2", "theme-contrast", str(rel),
                        f"{len(viol)} 项可读性未达标｜{'；'.join(viol[:4])}"))
    return out


def validate(career_dna_dir: str = "./career-dna"):
    base = Path(career_dna_dir).resolve()
    findings = []  # (level, code, name, message)

    if not base.exists():
        print(f"❌ 目录不存在: {base}")
        print("   请先运行 init_career_dna.py 初始化 Career DNA。")
        return None

    manifest = json.loads(find_manifest().read_text(encoding="utf-8"))
    entries = manifest["ssot_files"]
    declared = {e["filename"]: e for e in entries}
    draft_markers = tuple(manifest.get("draft_markers", ["_"]))
    ignored = set(manifest.get("ignored_names", []))

    print("=" * 66)
    print("  Career DNA 写入校验（Validate Write Gate）")
    print(f"  目录: {base}")
    print(f"  定义源: {find_manifest()}")
    print("=" * 66)

    # ---- P0/P1: 根目录条目对照 manifest ----
    present = {}
    for child in sorted(base.iterdir(), key=lambda p: p.name):
        name = child.name
        if name in ignored or name.startswith("."):
            continue
        if name.startswith(draft_markers):
            continue  # 草稿区：非 SSOT，允许存在
        present[name] = child
        if name not in declared:
            level = "P0"
            code = "unregistered-dir" if child.is_dir() else "orphan"
            findings.append(
                (level, code, name, f"{'目录' if child.is_dir() else '文件'}未在 manifest 登记")
            )

    for name, entry in declared.items():
        if name not in present:
            findings.append(("P1", "missing", name, "manifest 已声明但实际缺失"))

    # ---- P0: 跨文件长段落重复（双份维护漂移） ----
    occurrences = {}
    for name, child in present.items():
        if child.is_dir() or child.suffix != ".md":
            continue
        for norm, lineno, preview in collect_long_lines(child):
            occurrences.setdefault(norm, []).append((name, lineno, preview))

    for norm, hits in occurrences.items():
        files = {h[0] for h in hits}
        if len(files) > 1:
            detail = " / ".join(f"{n}:L{ln}" for n, ln, _ in hits)
            findings.append(
                (
                    "P0",
                    "duplicate-content",
                    norm[:40],
                    f"同一长段落出现在 {len(files)} 个文件 → {detail}",
                )
            )

    # ---- P2: 派生资产时间戳 ----
    for name, entry in declared.items():
        if entry.get("kind") != "derived":
            continue
        child = present.get(name)
        if child is None or child.is_dir():
            continue
        try:
            head = child.read_text(encoding="utf-8")[:2000]
        except Exception:
            continue
        if not (TIMESTAMP_RE.search(head) or any(k in head for k in TIMESTAMP_KEYS)):
            findings.append(
                ("P2", "no-timestamp", name, "派生资产缺少生成时间戳 / 源文件版本标注")
            )

    # ---- P1: 分区文件（derived + authored）标题完整性 ----
    # 针对"自动刷新把用户手写区分区整段吃掉"这一类事故 —— 肉眼是发现不了的。
    for name, entry in declared.items():
        regen = entry.get("regeneration") or {}
        if regen.get("mode") != "partial":
            continue
        child = present.get(name)
        if child is None or child.is_dir():
            continue
        declared_parts = list(regen.get("derived_parts", [])) + list(
            regen.get("authored_parts", [])
        )
        if not declared_parts:
            continue
        try:
            body = child.read_text(encoding="utf-8")
        except Exception:
            continue
        found = {int(m) for m in PART_HEADING_RE.findall(body)}
        missing = []
        for label in declared_parts:
            m = re.search(r"(\d+)", str(label))
            if m and int(m.group(1)) not in found:
                missing.append(str(label))
        if missing:
            findings.append(
                (
                    "P1",
                    "derived-part-drift",
                    name,
                    f"分区标题缺失: {' / '.join(missing)}"
                    f"（实见 Part {sorted(found)}）—— 手写区可能被自动刷新覆盖",
                )
            )

    # ---- P1: 反向护栏 —— 文中多出 manifest 未声明的 Part ----
    # derived-part-drift 是单向的（manifest → 文件，查「声明的 Part 有没有丢」）。
    # 这里补反向：文件里出现未声明的 Part —— 「新增 Part 忘记登记」对原闸门完全不可见。
    for name, entry in declared.items():
        regen = entry.get("regeneration") or {}
        if regen.get("mode") != "partial":
            continue
        child = present.get(name)
        if child is None or child.is_dir():
            continue
        declared_nums = set()
        for label in list(regen.get("derived_parts", [])) + list(
            regen.get("authored_parts", [])
        ):
            m = re.search(r"(\d+)", str(label))
            if m:
                declared_nums.add(int(m.group(1)))
        if not declared_nums:
            continue
        try:
            body = child.read_text(encoding="utf-8")
        except Exception:
            continue
        found = {int(m) for m in PART_HEADING_RE.findall(body)}
        undeclared = sorted(found - declared_nums)
        if undeclared:
            findings.append(
                (
                    "P1",
                    "undeclared-part",
                    name,
                    f"出现未声明的 Part: {undeclared}"
                    f"（manifest 已声明 Part {sorted(declared_nums)}）"
                    f" —— 新增 Part 必须同步登记 manifest",
                )
            )

    # ---- P2: 悬空锚点（引用了既不存在也没登记的文件） ----
    for name, child in present.items():
        if child.is_dir() or child.suffix != ".md":
            continue
        try:
            body = child.read_text(encoding="utf-8")
        except Exception:
            continue
        seen = set()
        for ref in ANCHOR_RE.findall(body):
            if ref in seen or ref == name:
                continue
            seen.add(ref)
            if ref in JD_OUTPUT_NAMES or ref in declared or (base / ref).exists():
                continue
            findings.append(
                ("P2", "unresolved-anchor", name, f"引用了不存在的文件 → {ref}")
            )

    # ---- P2: 幽灵文件引用（非 NN_ 前缀 / 变量化路径的 .md 引用） ----
    # 与 unresolved-anchor 互补：后者只认 NN_xxx.md；本规则覆盖 `{track}_strategy.md`
    # 这类「变量化路径」。
    # **扫描面 = 4 个域**（v2.33.0 · `` / `` 扩面）：
    #   ① career-dna/ 根文件 ② skill 自带 assets/templates/（种子，指针必须真实）
    #   ③ references/（skill 侧规范文档）④ 10_career_tracks/（赛道文件）
    # ③④ 的解析基准 = **文件自身目录**（见 `_ghost_ref_exists` 的域分级说明）——
    # 不这样做会把大量正确引用判成幽灵（实测）。
    ghost_targets = [(n, p, None) for n, p in present.items()]
    skill_root = Path(__file__).resolve().parent.parent
    templates_root = skill_root / "assets" / "templates"
    if templates_root.is_dir():
        for tpl in sorted(templates_root.rglob("*.md")):
            ghost_targets.append((tpl.name, tpl, None))
    for scope_dir, scope_label in (
        (skill_root / "references", "references"),
        (base / "10_career_tracks", "10_career_tracks"),
    ):
        if not scope_dir.is_dir():
            continue
        for p in sorted(scope_dir.rglob("*.md")):
            ghost_targets.append((f"{scope_label}/{p.name}", p, p.parent))

    for name, path, own_dir in ghost_targets:
        if path.is_dir():
            continue
        try:
            body = path.read_text(encoding="utf-8")
        except Exception:
            continue
        seen = set()
        for ref in GHOST_REF_RE.findall(body):
            ref = ref.strip()
            if not ref or ref in seen:
                continue
            seen.add(ref)
            if _ghost_ref_exists(ref, base, declared, own_dir):
                continue
            findings.append(
                ("P2", "ghost-file-ref", name, f"引用了不存在的文件 → {ref}")
            )

    # ---- P2: 赛道置信度一致性（v2.32.0 · track-confidence-consistency） ----
    # 病根：赛道分值曾靠人工核对兜住 —— 实测某赛道拆分后 README 仍留有旧分值
    # （与赛道文件不一致），**闸门零覆盖**。本项只查「数值一致性」，不查排序合理性（优先级序属人定）。
    tracks_dir = base / "10_career_tracks"
    if tracks_dir.is_dir():
        conf = {}       # 文件名 -> cell
        skipped = []    # 分解式不可解析（须打印「未校验」，不报 P2）
        for tf in sorted(tracks_dir.glob("*.md")):
            if tf.name == "README.md" or tf.name.startswith("_"):
                continue
            try:
                tb = tf.read_text(encoding="utf-8")
            except Exception:
                continue
            cell = _track_conf_cell(tb)
            if cell is None:
                continue                      # 无该行 = 尚未填（不属本项管辖）
            c, e, r, k = cell
            conf[tf.name] = c
            if e is None:
                skipped.append(tf.name)
                continue
            calc = e * 0.4 + r * 0.35 + k * 0.25
            if abs(calc - c) > 0.5:
                findings.append(
                    ("P2", "track-confidence-consistency", tf.name,
                     f"分解式 {e}×40% + {r}×35% + {k}×25% = {calc:.1f} ≠ cell {c}")
                )

        readme = tracks_dir / "README.md"
        if readme.is_file() and conf:
            rb = readme.read_text(encoding="utf-8")
            mism = []
            # ① 优先级表：`| 2 | <赛道显示名> | NN% | \`<赛道slug>.md\` | …`
            for m in re.finditer(r"^\|[^|\n]*\|[^|\n]*\|\s*(\d+)%\s*\|\s*`([\w.\-]+\.md)`", rb, re.M):
                pct, fn = int(m.group(1)), m.group(2)
                if fn in conf and pct != conf[fn]:
                    mism.append(f"优先级表 {fn} {pct}% ≠ {conf[fn]}")
            # ② Track 导航表：`| [<赛道显示名](<赛道slug>.md) | NN% | …`
            for m in re.finditer(r"^\|\s*\[[^\]]+\]\(([\w.\-]+\.md)\)\s*\|\s*(\d+)%\s*\|", rb, re.M):
                fn, pct = m.group(1), int(m.group(2))
                if fn in conf and pct != conf[fn]:
                    mism.append(f"导航表 {fn} {pct}% ≠ {conf[fn]}")
            for msg in mism:
                findings.append(("P2", "track-confidence-consistency", "README.md", msg))
        if skipped:
            print(f"   ℹ️ track-confidence-consistency：{len(skipped)} 条分解式不可解析 ⇒ 未校验（{', '.join(skipped[:4])}…）")

        # ---- P2: Track Strategy 段形（v2.32.0 · track-strategy-schema） ----
        # 病根：该段此前闸门零覆盖（全库检索 `Track Strategy` 0 命中）⇒ 段缺失 / S 节缺档
        # 均不可机械检出（实测曾把「某成果指标 X→Y 天」当独立项目 / 故事条目引用）。
        for tf in sorted(tracks_dir.glob("*.md")):
            if tf.name == "README.md" or tf.name.startswith("_"):
                continue
            try:
                tb = tf.read_text(encoding="utf-8")
            except Exception:
                continue
            if "## Track Strategy" not in tb:
                findings.append(("P2", "track-strategy-schema", tf.name, "缺少 `## Track Strategy` 段"))
                continue
            seg = tb.split("## Track Strategy", 1)[1].split("\n## ", 1)[0]
            miss = [s for s in ("S1", "S2", "S3", "S4")
                    if not re.search(r"^### %s\." % s, seg, re.M)]
            if miss:
                findings.append(
                    ("P2", "track-strategy-schema", tf.name, f"缺节：{', '.join(miss)}"))

        # ---- P2: 投递追踪表三列一致性（v2.39.0 · application-track-schema） ----
        # 病根：Mode D 每次都产出 Track/Match，但 tracker 无结构化列 ⇒ 多次分析仅少数被复用，
        #   「该重点投哪条赛道」永远无人回答。本项守三列的取值域 + 「与 01 报告一致」。
        # 误报边界：tracker 缺失 / 三列未加（旧实例）/ 对应 01 报告取不到 ⇒ **skip，绝不报 P2**。
        _tracker = base.parent / "application-tracker" / "01_application_index.md"
        if not _tracker.is_file():
            print("   ℹ️ application-track-schema：未找到 tracker ⇒ 未校验")
        else:
            _trows = _parse_tracker_rows(_tracker)
            if _trows is None:
                print("   ℹ️ application-track-schema：tracker 无 Track/Match/Outcome 三列（旧实例）⇒ 未校验")
            else:
                _tset = {p.stem for p in tracks_dir.glob("*.md")
                         if p.name != "README.md" and not p.name.startswith("_")}
                _outc = {"—", "NONE", "SCREEN", "INTERVIEW", "REJECT", "OFFER"}
                _nc = _nm = 0
                for r in _trows:
                    _who = f"{r['company']} / {r['role']}"
                    if r["track"] not in _tset and r["track"] not in {"none", "—"}:
                        findings.append(("P2", "application-track-schema", _who,
                                         f"Track `{r['track']}` 不在赛道取值域内"))
                    if r["match"] != "—" and not re.fullmatch(r"\d{1,3}", r["match"]):
                        findings.append(("P2", "application-track-schema", _who,
                                         f"Match `{r['match']}` 非 0–100 整数或 —"))
                    if r["outcome"] not in _outc:
                        findings.append(("P2", "application-track-schema", _who,
                                         f"Outcome `{r['outcome']}` 不在枚举内"))
                    _pk = r["pack"].strip()
                    if not _pk.startswith("../resume-outputs/"):
                        _nc += 1
                        continue
                    _rep = base.parent / _pk[3:] / "01_jd_match_report.md"
                    _rt, _rm = _report01_meta(_rep)
                    if _rt is None and _rm is None:
                        _nc += 1
                        continue
                    if _rt and r["track"] not in {"—", _rt}:
                        findings.append(("P2", "application-track-schema", _who,
                                         f"Track `{r['track']}` ≠ 01 报告 `{_rt}`"))
                    if _rm and r["match"] not in {"—", _rm}:
                        findings.append(("P2", "application-track-schema", _who,
                                         f"Match {r['match']} ≠ 01 报告 {_rm}"))
                if _nc:
                    print(f"   ℹ️ application-track-schema：{_nc} 行无 01 报告可对 ⇒ 仅校取值域")

    # ---- P2: 校验项登记 ↔ 实现一致性（元校验 · gate-check-registry） ----
    # 「声明了机制却无实现」是反复出现的病根（`stale` 取值 / `track-confidence-consistency` 均属此族）。
    # 用闸门自查：manifest.gate_checks 登记的 code 必须在源码里真实出现，否则即空声明。
    _reg = manifest.get("gate_checks") or []
    if _reg:
        _src = Path(__file__).read_text(encoding="utf-8")
        _missing = [c.get("code") for c in _reg
                    if c.get("code") and f'"{c["code"]}"' not in _src]
        if _missing:
            findings.append(
                ("P2", "gate-check-registry", "career_dna_manifest.json",
                 f"已登记但源码无实现：{', '.join(_missing)}"))

    # ---- P2: 产物侧年限口径（v2.32.0 · format-source-consistency 子项 · v2.35.0 去硬编码） ----
    # 真源 = 02_timeline.md「年限口径」受控块（v2.34.0 起为**三值 + 渠道取值表**）。
    # **允许值一律从真源解析**（`_tenure_allow_values`），脚本内**禁写死具体年限** ——
    #   写死即第二真源：真源一改（单值 → 三值），校验就与真源对打，产出假阳性，
    #   并反向逼生成端写出与渠道表相反的字段（某历史投递包实测踩中）。
    # 只查**日期门槛之后**的包（`RESUME_OUTPUT_GATE_FROM`）—— 历史包按「不回补」，永久豁免。
    # 误报边界：真源解析失败 / 字段内无数值 ⇒ **skip 并打印「未校验」，绝不报 P2**。
    _tenure_allowed, _tenure_vals = _tenure_allow_values(base)
    if not _tenure_allowed:
        print("  [skip] 年限口径真源解析失败 ⇒ 「产物侧年限口径」本项未校验")
    _sg_file = base / "04_skill_graph.md"
    _sg_text = ""
    if _sg_file.is_file():
        try:
            _sg_text = _sg_file.read_text(encoding="utf-8")
        except Exception:
            _sg_text = ""
    if not _sg_text:
        print("  [skip] 04_skill_graph 读取失败 => 「核心能力工具位」本项未校验")
    _ro_root = base.parent / "resume-outputs"
    if _ro_root.is_dir():
        for _pack in sorted(_ro_root.iterdir()):
            if not _pack.is_dir() or len(_pack.name) < 8 or not _pack.name[:8].isdigit():
                continue
            if _pack.name[:8] < RESUME_OUTPUT_GATE_FROM:
                continue
            for _fn in ("02_resume_cn.md", "deliverables/02_resume_cn_final.md"):
                _f = _pack / _fn
                if not _f.is_file():
                    continue
                try:
                    _b = _f.read_text(encoding="utf-8")
                except Exception:
                    continue
                # 核心能力工具位（v2.37.0）—— 放在年限判断**之前**：
                # 否则「无工作年限字段」的包会在下方 continue 掉、本项被漏检。
                if _sg_text:
                    # 净化产物（*_final.md）本就会剥掉所有注释 ⇒ 不要求 tool-slot 留痕，
                    # 否则「按规则净化」会被闸门判违规（自相矛盾）。
                    for _where, _msg in _capability_tool_findings(
                            _b, "%s/%s" % (_pack.name, _fn), _sg_text,
                            require_trace="final" not in _fn):
                        findings.append(("P2", "capability-tool-slot", _where, _msg))

                _m = re.search(r"\*\*工作年限\*\*\s*[:：]\s*(.+)", _b)
                if not _m:
                    continue
                _val = _m.group(1).strip()
                if not _tenure_allowed:
                    continue
                _nm = re.search(r"\d+(?:\.\d+)?", _val)
                if not _nm:
                    continue
                if float(_nm.group(0)) not in _tenure_allowed:
                    findings.append((
                        "P2", "format-source-consistency", f"{_pack.name}/{_fn}",
                        f"工作年限「{_val[:18]}」的数值不在受控口径 "
                        f"{sorted(_tenure_allowed)} 内（真源 = 02_timeline.md 年限口径）"
                    ))

    # ---- P2: 残留规则编号引用（下游引用了真源已废弃的编号） ----
    # 真源 = references/online_profile_generation.md；扫描 references/ + assets/templates/。
    # 因果链：真源重编号 → 下游仍写旧号 → 生成器找不到 → 规则未进入执行链。
    rule_src = (
        Path(__file__).resolve().parent.parent
        / "references"
        / "online_profile_generation.md"
    )
    if rule_src.is_file():
        valid_rules = set(RULE_DEF_RE.findall(rule_src.read_text(encoding="utf-8")))
        rule_targets = []
        refs_root = Path(__file__).resolve().parent.parent / "references"
        if refs_root.is_dir():
            rule_targets += sorted(refs_root.rglob("*.md"))
        if templates_root.is_dir():
            rule_targets += sorted(templates_root.rglob("*.md"))
        for path in rule_targets:
            try:
                body = path.read_text(encoding="utf-8")
            except Exception:
                continue
            seen_rules = set()
            for lineno, line in enumerate(body.split("\n"), 1):
                if _is_rule_provenance(line):
                    continue
                for ref in RULE_REF_RE.findall(line):
                    if ref in valid_rules or ref in seen_rules:
                        continue
                    seen_rules.add(ref)
                    findings.append(
                        (
                            "P2",
                            "stale-rule-ref",
                            path.name,
                            f"第 {lineno} 行引用了真源不存在的规则编号 → {ref}",
                        )
                    )

    # ---- P2: 01 报告落点漂移（「写入 01 Part N」指向 canonical 不存在的章节） ----
    # 真源 = pack_templates 的 01 报告模板标题骨架。缺失即报错，不回落（与 manifest 同规）。
    tpl01 = Path(__file__).resolve().parent.parent / REPORT01_TEMPLATE_REL
    if not tpl01.is_file():
        findings.append(
            (
                "P2",
                "write-target-drift",
                str(REPORT01_TEMPLATE_REL),
                "找不到 canonical 01 报告模板（唯一定义源缺失）→ 无法校验落点，不回落",
            )
        )
    else:
        skeleton = tpl01.read_text(encoding="utf-8")
        top_parts = {int(n) for n in PART_TOP_RE.findall(skeleton)}
        sub_parts = {f"{a}.{b}" for a, b in PART_SUB_RE.findall(skeleton)}
        drift_targets = []
        drift_root = Path(__file__).resolve().parent.parent / "references"
        if drift_root.is_dir():
            drift_targets += sorted(drift_root.rglob("*.md"))
        if templates_root.is_dir():
            drift_targets += sorted(templates_root.rglob("*.md"))
        for path in drift_targets:
            try:
                body = path.read_text(encoding="utf-8")
            except Exception:
                continue
            seen_drift = set()
            for lineno, line in enumerate(body.split("\n"), 1):
                if not WRITE_VERB_RE.search(line):
                    continue
                for m in _report01_part_refs(line):
                    major, minor = m.group(1), m.group(2)
                    key = f"{major}.{minor}" if minor else None
                    ok = key in sub_parts if key else int(major) in top_parts
                    if ok:
                        continue
                    token = f"Part {major}" + (f".{minor}" if minor else "")
                    if token in seen_drift:
                        continue
                    seen_drift.add(token)
                    findings.append(
                        (
                            "P2",
                            "write-target-drift",
                            path.name,
                            f"第 {lineno} 行落点「{token}」在 01 报告骨架中不存在"
                            f"（canonical 顶层 Part {sorted(top_parts)}）"
                            " —— 落点漂移，须改指现行章节",
                        )
                    )

    # ---- P2: 04b 赛道覆盖（每 TC 段内赛道条目数 = 实有赛道数） ----
    # 与模板中已写入的「目录驱动」规则同源 —— 把模板注释升级为可执行闸门。
    # 只扫 career-dna/ 根目录文件（模板本身是占位骨架，不参与判定）。
    tracks_dir = base / "10_career_tracks"
    if tracks_dir.is_dir():
        track_files = [
            p
            for p in tracks_dir.glob("*.md")
            if p.is_file() and p.stem.lower() != "readme" and not p.name.startswith("_")
        ]
        track_count = len(track_files)
        if track_count:
            for name, child in present.items():
                if child.is_dir() or child.suffix != ".md":
                    continue
                try:
                    body = child.read_text(encoding="utf-8")
                except Exception:
                    continue
                if "Position Constraint" not in body:
                    continue
                lines = body.split("\n")
                heads = [
                    i for i, l in enumerate(lines) if POSITION_SECTION_RE.match(l)
                ]
                bad = []
                for h in heads:
                    end = len(lines)
                    for j in range(h + 1, len(lines)):
                        if ANY_HEADING_RE.match(lines[j]):
                            end = j
                            break
                    got = _count_track_entries(lines[h + 1 : end])
                    if got != track_count:
                        bad.append(f"L{h + 1}: {got}")
                if bad:
                    findings.append(
                        (
                            "P2",
                            "track-constraint-coverage",
                            name,
                            f"{len(bad)} 个 TC 段的赛道条目数 ≠ 实有赛道 {track_count}"
                            f"（{'; '.join(bad)}）—— 按 `10_career_tracks/` 目录驱动补齐",
                        )
                    )

    # ---- P2: Role Snapshot 结构契约（段完整性 / Track 取值 / 别名冲突） ----
    # 扫 knowledge/role_snapshots/（base 的同级目录）。README 是索引，不是快照，跳过。
    rs_dir = base.parent / "knowledge" / "role_snapshots"
    if rs_dir.is_dir():
        tracks_root = base / "10_career_tracks"
        track_names = set()
        if tracks_root.is_dir():
            track_names = {
                q.stem
                for q in tracks_root.glob("*.md")
                if q.is_file() and q.stem.lower() != "readme"
            }

        alias_owner = {}
        for path in sorted(rs_dir.glob("*.md")):
            if path.stem.lower() == "readme":
                continue
            try:
                body = path.read_text(encoding="utf-8")
            except Exception:
                continue
            problems = []

            # ① 段完整性 —— 旧实例走迁移白名单（已知缺口，不逐日刷屏）
            if path.name not in ROLE_SNAPSHOT_MIGRATION_WHITELIST:
                heads = "\n".join(
                    ln for ln in body.split("\n") if ln.startswith("## ")
                )
                missing = [s for s in ROLE_SNAPSHOT_SEGMENTS if s not in heads]
                if missing:
                    problems.append(f"缺段 {' / '.join(missing)}")

            # ② Track 取值真实性 —— 受控取值：赛道文件名 或 none（解释写 Track Note）
            m_track = RS_TRACK_RE.search(body)
            if not m_track:
                problems.append("缺 Track 字段")
            else:
                val = m_track.group(1).strip().strip("`*").strip()
                if val.lower() != "none" and track_names and val not in track_names:
                    problems.append(
                        f"Track 取值 `{val}` 非法 —— 只允许 "
                        f"{'/'.join(sorted(track_names))} 或 none，解释请写 Track Note"
                    )

            # ④ Observed Companies 受控格式 —— 「新赛道发现」判据的唯一输入
            m_comp = RS_COMPANIES_RE.search(body)
            if not m_comp:
                problems.append("缺 Observed Companies 字段")
            else:
                stripped = RS_COMPANY_PAREN_RE.sub(" ", m_comp.group(1))
                tokens = [
                    t.strip()
                    for t in RS_COMPANY_SPLIT_RE.split(stripped)
                    if t.strip()
                ]
                if not tokens:
                    problems.append("Observed Companies 无可解析公司名（剥离括注后为空）")
                else:
                    bad = [
                        t
                        for t in tokens
                        if len(t) > COMPANY_TOKEN_MAX_LEN
                        or any(c in t for c in COMPANY_TOKEN_BAD_CHARS)
                    ]
                    if bad:
                        problems.append(
                            "Observed Companies 受控格式违规 —— 说明须写 `` 括注，"
                            f"不得平铺进公司名（可疑片段: {' | '.join(bad[:3])}）"
                        )

            # ③ 别名冲突 —— 整词比对（子串比对会把「[角色]（[方向] 方向）」
            #    误判为与「[角色]」冲突 → 假阳性）
            m_alias = RS_ALIAS_RE.search(body)
            if m_alias:
                for alias in m_alias.group(1).replace("，", ",").split(","):
                    alias = alias.strip().strip("`* ")
                    if alias:
                        alias_owner.setdefault(alias, set()).add(path.name)

            if problems:
                findings.append(
                    ("P2", "role-snapshot-schema", path.name, "；".join(problems))
                )

        conflicts = []
        for alias, owners in sorted(alias_owner.items()):
            if len(owners) > 1:
                conflicts.append(f"`{alias}`（{' / '.join(sorted(owners))}）")
        if conflicts:
            # 聚合为一条 —— 逐别名报会在近似岗位同时建档时一次产 N 条同码 finding，
            # 噪音大且让 P2 计数虚高（本闸门的既有设计原则：只报「有哪类问题」，不逐条刷屏）。
            findings.append(
                (
                    "P2",
                    "role-snapshot-schema",
                    "aliases",
                    f"{len(conflicts)} 个别名跨快照冲突 → {'；'.join(conflicts)}"
                    " —— 须人工判定归属，不得两边都留",
                )
            )

    # ---- P2: 轨内子域清单 · 注册完整性（v2.41.0） ----
    # 原提案 = 「同 track 内快照的 Core Skills 重合度低于阈值 ⇒ 提示复核拆轨」。
    # ⚠️ **该提案已被实测证伪**：中文 Core Skills 用空格分词无意义；
    #    改用中文字符 bigram 后，**所有**赛道（含已判「不拆 · 证据可复用性高」的赛道）
    #    两两包含度一律偏低 ⇒ 该规则在任何阈值下都会**全量误报**。
    # ⇒ 改用**注册完整性**判据（构造上零误报）：已贴赛道标签的快照**必须**在
    #    `10_career_tracks/README.md`「轨内子域清单」对应赛道行登记过；
    #    反向亦查（清单登记了但总表没有 / 赛道不符）。
    #    这条真正补的是原始缺口：「已分类项永不复查」—— 新快照贴标签后若忘了
    #    回写清单 ⇒ 机械报出，而不是静默腐烂。
    findings.extend(_track_subdomain_findings(base))

    # ---- P2: 07 Career Identity 层契约（层完整性 / Layer 2 非空 / 字段取值 / TC 编号） ----
    identity_path = base / "07_career_identity.md"
    if identity_path.is_file():
        try:
            body = identity_path.read_text(encoding="utf-8")
        except Exception:
            body = ""
        problems = []

        # ① 层完整性
        heads = "\n".join(ln for ln in body.split("\n") if ln.startswith("## "))
        missing = [s for s in IDENTITY_LAYERS if s not in heads]
        if missing:
            problems.append(f"缺层 {' / '.join(missing)}")

        # ② Layer 2 非空（未声明 / 待声明）
        if "[待声明]" in body:
            problems.append("Layer 2 含 `[待声明]` —— 未完成声明（见 08_question_backlog）")
        elif "[一句话市场身份" in body or "[定位方向" in body:
            problems.append("Layer 2 仍为模板占位符 —— 未采集（须走 Mode A Step 8 采集协议）")

        # ③Layer 2 的 Track 取值 ∈ 赛道文件名 ∪ {none}
        tracks_root = base / "10_career_tracks"
        id_track_names = set()
        if tracks_root.is_dir():
            id_track_names = {
                q.stem
                for q in tracks_root.glob("*.md")
                if q.is_file() and q.stem.lower() != "readme"
            }
        for val in ID_TRACK_RE.findall(body):
            v = val.strip()
            if v.startswith(ID_PLACEHOLDER_PREFIX):
                continue
            if v.lower() != "none" and v not in id_track_names:
                problems.append(
                    f"Track 取值 `{v}` 非法 —— 只允许 "
                    f"{'/'.join(sorted(id_track_names)) or '(无赛道文件)'} 或 none"
                )

        # ④Layer 5 的收录标注 ∈ Layer 2 条目名 ∪ {none}
        l2_names = _extract_layer2_names(body)
        for val in ID_LISTED_RE.findall(body):
            v = val.strip()
            if v.startswith(ID_PLACEHOLDER_PREFIX):
                continue
            if v.lower() != "none" and v not in l2_names:
                problems.append(
                    f"收录标注 `{v}` 悬空 —— 必须是本文 Layer 2 的条目名或 none"
                )

        # ⑤Layer 4 的 TC 编号必须存在于 04b
        cb = base / "04b_transferable_capabilities.md"
        if cb.is_file():
            try:
                have = {
                    f"TC{m}" for m in ID_TC_RE.findall(cb.read_text(encoding="utf-8"))
                }
            except Exception:
                have = set()
            for m in sorted(set(ID_TC_RE.findall(body))):
                if f"TC{m}" not in have:
                    problems.append(f"Layer 4 引用 `TC{m}` 在 04b 中不存在")

        if problems:
            findings.append(
                ("P2", "identity-layer-schema", identity_path.name, "；".join(problems[:4]))
            )

    # ---- P2: manifest 权重合计（v2.22.0） ----
    # 「权重」语义 = 占整体完整度的百分比 ⇒ 合计必须恰为 100，否则 09 报表的分母失真、
    # 各模块标注的「权重 %」无法据以手算复核。v2.11.0 加入 13 号文件时漏做重分配（漂到 105），
    # 此后 10 个版本无人发现 ⇒ 把该不变量机械化。
    weight_sum = sum(int(e.get("weight", 0) or 0) for e in entries)
    if weight_sum != 100:
        findings.append(
            (
                "P2",
                "weight-sum",
                "career_dna_manifest.json",
                f"权重合计 = {weight_sum}%，应为 100 —— 新增文件后必须同步重分配既有权重"
                "（四件套第 ③ 步：给出权重）",
            )
        )

    # ---- P2: Skill Snapshot 结构契约（段完整性 / 文件名↔Domain / 索引一致性 / 未建档 Domain） ----
    # 扫 knowledge/skill_snapshots/（base 的同级目录）。README 是索引，不是快照，跳过。
    ss_dir = base.parent / "knowledge" / "skill_snapshots"
    if ss_dir.is_dir():
        ss_present = [
            p
            for p in sorted(ss_dir.glob("*.md"))
            if p.is_file() and p.stem.lower() != "readme"
        ]

        # ③ 索引一致性 —— README 存在时双向比对（单向检查会漏「索引悬空」）
        ss_readme = ss_dir / "README.md"
        if ss_readme.is_file():
            indexed = set()
            for ln in ss_readme.read_text(encoding="utf-8").split("\n"):
                for m in SS_INDEX_LINK_RE.finditer(ln):
                    indexed.add(m.group(1).strip())
            missing_in_index = [p.name for p in ss_present if p.name not in indexed]
            dangling = sorted(n for n in indexed if not (ss_dir / n).is_file())
            if missing_in_index or dangling:
                parts = []
                if missing_in_index:
                    parts.append(
                        f"目录有 {len(missing_in_index)} 个快照未登记"
                        f"（{' / '.join(missing_in_index[:4])}）"
                    )
                if dangling:
                    parts.append(f"索引悬空 {len(dangling)} 行（{' / '.join(dangling[:4])}）")
                findings.append(
                    (
                        "P2",
                        "skill-snapshot-schema",
                        "README.md",
                        "；".join(parts)
                        + " —— Mode A Step 9.6 / Mode D Step 10 B 必须回写本表",
                    )
                )

        for path in ss_present:
            try:
                body = path.read_text(encoding="utf-8")
            except Exception:
                continue
            problems = []

            # ① 段完整性 —— 旧实例走迁移白名单（已知缺口，不逐日刷屏）
            if path.name not in SKILL_SNAPSHOT_MIGRATION_WHITELIST:
                heads = "\n".join(ln for ln in body.split("\n") if ln.startswith("## "))
                miss = [s for s in SKILL_SNAPSHOT_SEGMENTS if s not in heads]
                if miss:
                    problems.append(f"缺段 {' / '.join(miss)}")

            # ② 文件名 ↔ Domain 字段一致（受控命名）
            m_dom = SS_DOMAIN_RE.search(body)
            if not m_dom:
                problems.append("缺 Domain（领域）字段")
            else:
                raw = m_dom.group(1).strip()
                if not raw.startswith(ID_PLACEHOLDER_PREFIX):
                    expect = _domain_to_filename(raw)
                    if expect and expect != path.stem:
                        problems.append(
                            f"文件名与 Domain 字段不一致 —— 字段 `{raw}` 应转名 `{expect}.md`，"
                            f"实际 `{path.name}`（命名规则见 Mode A Step 9.6）"
                        )

            if problems:
                findings.append(
                    ("P2", "skill-snapshot-schema", path.name, "；".join(problems))
                )

        # ④ 未建档 Domain —— 聚合为一条（逐 Domain 报会在建档期产 N 条同码 finding）
        sg = base / "04_skill_graph.md"
        if sg.is_file():
            try:
                doms = _extract_overview_domains(sg.read_text(encoding="utf-8"))
            except Exception:
                doms = []
            if doms:
                have = {p.stem for p in ss_present}
                missing_dom = [d for d in doms if _domain_to_filename(d) not in have]
                if missing_dom:
                    findings.append(
                        (
                            "P2",
                            "skill-snapshot-schema",
                            "domains",
                            f"{len(missing_dom)} 个 Domain 未建档 → "
                            f"{' / '.join(missing_dom[:6])}"
                            "（建档 = Mode A Step 9.6；**只搬用户数据，禁代填市场情报**）",
                        )
                    )

    # ---- P2: 作品集案例库结构契约（索引一致性 / 必备节 / 受控字段 / 规模主谓） ----
    # 扫 portfolio-outputs/（base 同级）。README 是索引，不是案例，跳过。
    # 规则真源 = references/portfolio_outputs.md；必备节 = 模板 XX_portfolio.md 的 H2 集合。
    po_dir = base.parent / "portfolio-outputs"
    if po_dir.is_dir():
        po_tpl = find_manifest().parent.parent / PORTFOLIO_TEMPLATE_REL
        po_required = None
        if po_tpl.is_file():
            try:
                po_required = _portfolio_required_segments(po_tpl.read_text(encoding="utf-8"))
            except Exception:
                po_required = None

        po_present = [
            p for p in sorted(po_dir.glob("*.md"))
            if p.is_file() and p.stem.lower() != "readme"
        ]
        po_index, po_dangling = {}, []
        po_readme = po_dir / "README.md"
        if po_readme.is_file():
            try:
                po_index, po_dangling = _parse_portfolio_index(
                    po_readme.read_text(encoding="utf-8"), po_dir
                )
            except Exception:
                po_index, po_dangling = {}, []
            if po_dangling:
                findings.append((
                    "P2", "portfolio-output-schema", "README.md",
                    f"索引悬空 {len(po_dangling)} 行（{' / '.join(po_dangling[:3])}）"
                    " —— 索引表每行须指向真实存在的文件"
                ))

            # ---- ③ 受控字段：状态 ∈ 值域（v2.32.0）----
            # 值域真源 = references/portfolio_outputs.md §6「状态取值域」；
            # `stale` 为新增（源变更后案例正文未同步 ⇒ 待刷新，禁自动改写正文）。
            PF_STATE_VALUES = ("Ready", "Need Evidence", "辅助材料", "内部工作稿", "模板", "stale")
            bad_state = []
            for fn, raw in _portfolio_index_states(po_readme.read_text(encoding="utf-8")):
                if fn not in po_index:
                    continue
                if not any(v in raw for v in PF_STATE_VALUES):
                    bad_state.append(f"{fn} → {raw[:20]}")
            if bad_state:
                findings.append((
                    "P2", "portfolio-output-schema", "README.md",
                    f"状态取值越界 {len(bad_state)} 行（{' / '.join(bad_state[:3])}）"
                    " —— 须 ∈ {✅ Ready / ⚠️ Need Evidence / 📄 辅助材料 / ⚠️ 内部工作稿 / 🧩 模板 / 🕒 stale}"
                ))

        registered_variants = {v for (_k, v) in po_index.values() if v}
        bad_cases = []
        for path in po_present:
            try:
                body = path.read_text(encoding="utf-8")
            except Exception:
                continue
            meta = po_index.get(path.name)
            kind = meta[0] if meta else "case"
            problems = []
            if meta is None:
                problems.append("未在 README 索引登记")
            if kind == "case":
                fields = {m.group(1): m.group(2).strip() for m in PF_FIELD_RE.finditer(body)}
                disc, var = fields.get("Disclosure", ""), fields.get("Variant", "")
                if not fields.get("Project", ""):
                    problems.append("缺 `Project`")
                if not var:
                    problems.append("缺 `Variant`")
                elif var != PF_VARIANT_NONE and var not in registered_variants:
                    problems.append(f"`Variant`=`{var}` 未在索引登记")
                if not disc:
                    problems.append("缺 `Disclosure`")
                elif disc not in PF_DISCLOSURE_VALUES:
                    problems.append(f"`Disclosure`=`{disc}` 非法（∈ 对外/面试/内部）")
                if po_required:
                    miss = [s for s in sorted(po_required) if s not in _norm_h2_set(body)]
                    if miss:
                        problems.append(f"缺必备节 {' / '.join(miss)}")
            for m in PF_SCALE_VERB_RE.finditer(body):
                if int(m.group(2)) > PF_DIRECT_TEAM_MAX:
                    problems.append(f"规模主谓越界 `{m.group(0)}`（直接带团队上限 {PF_DIRECT_TEAM_MAX}）")
                    break
            if problems:
                bad_cases.append((path.name, problems))

        if bad_cases:
            head = " / ".join(n for n, _ in bad_cases[:3])
            more = f" …" if len(bad_cases) > 3 else ""
            detail = "；".join(f"{n}: {','.join(p)}" for n, p in bad_cases[:3])
            findings.append((
                "P2", "portfolio-output-schema", f"{len(bad_cases)} 个案例未登记/不合规",
                f"{head}{more} —— {detail}"
                "（登记 = 补 3 受控字段 + README 索引行；规则 → references/portfolio_outputs.md）"
            ))

    # ---- P2: PDF 字形覆盖（缺字形 = 静默丢字；reportlab 无字体回退） ----
    # 只扫「会被渲染器绘制的文本源」，不扫 career-dna（它是**上游源**，本身不进 PDF）。
    g_root = base.parent
    g_skill = find_manifest().parent.parent
    g_cmap = _font_cmap(g_skill / GLYPH_FONT_REL)
    if g_cmap:
        # ① 字体是否仍覆盖「必保字形清单」（真源 = build_cn_font.py 的 CHECKLIST）
        g_check = _source_literal(g_skill / GLYPH_FONT_BUILDER_REL, "CHECKLIST")
        if g_check:
            g_lost = sorted({c for c in g_check if ord(c) not in g_cmap})
            if g_lost:
                findings.append((
                    "P2", "pdf-glyph-coverage", GLYPH_FONT_REL.name,
                    f"字体缺必保字形 {' '.join(g_lost)} "
                    f"（必保清单真源 = scripts/build_cn_font.py 的 CHECKLIST；"
                    "重跑 `build_cn_font.py --build --out <DIR>`（再 `--install <DIR>`） 重建字体）"
                ))
        # ② 渲染文本 × 字体 cmap × 降级表
        g_fb = _source_literal(g_skill / GLYPH_RENDERER_REL, "_ARROW_FALLBACK") or {}
        g_miss, g_soft, g_corrupt = {}, {}, {}
        for g_sub, g_pat in GLYPH_SCAN_GLOBS:
            g_dir = g_root / g_sub
            if not g_dir.is_dir():
                continue
            for g_p in sorted(g_dir.glob(g_pat)):
                if not g_p.is_file() or g_p.name.lower() in GLYPH_SKIP_NAMES:
                    continue
                try:
                    g_body = g_p.read_text(encoding="utf-8")
                except Exception:
                    continue
                g_rel = g_p.relative_to(g_root).as_posix()
                for g_lno, g_line in enumerate(g_body.split("\n"), 1):
                    for g_ch in g_line:
                        g_cp = ord(g_ch)
                        if (g_cp in g_cmap or g_ch in g_fb
                                or g_ch in GLYPH_INVISIBLE_OK):
                            continue                  # 有真字形 / 有降级 / 不可见
                        if g_cp == GLYPH_CORRUPT_CP:
                            g_corrupt.setdefault(g_rel, []).append(g_lno)
                            continue                  # 先于豁免判定 —— 它也是 So
                        g_cat = unicodedata.category(g_ch)
                        if g_cat in GLYPH_EXEMPT_CATS:
                            continue
                        if g_cat in GLYPH_GENERIC_FALLBACK_CATS:
                            # 渲染器已按类降级（有损、不丢字）⇒ 单列，报「建议改用文字」
                            g_soft.setdefault((g_ch, g_cp), {}).setdefault(g_rel, []).append(g_lno)
                        else:
                            g_miss.setdefault((g_ch, g_cp), {}).setdefault(g_rel, []).append(g_lno)

        if g_miss:
            g_total = sum(len(v) for d in g_miss.values() for v in d.values())
            g_parts = []
            for (g_ch, g_cp), g_files in sorted(g_miss.items(), key=lambda kv: kv[0][1])[:5]:
                g_loc = " / ".join(
                    f"{f}:{','.join(str(n) for n in ns[:3])}"
                    for f, ns in sorted(g_files.items())[:2]
                )
                g_parts.append(f"`{g_ch}` U+{g_cp:04X} × {sum(len(n) for n in g_files.values())}（{g_loc}）")
            g_more = "；…" if len(g_miss) > 5 else ""
            findings.append((
                "P2", "pdf-glyph-coverage", f"{g_total} 处缺字形 / {len(g_miss)} 类",
                "；".join(g_parts) + g_more
                + " —— 这些字符在 PDF 中会**静默丢字**（reportlab 无字体回退）。"
                "修法：补进 `export_resume.py` 的 `_ARROW_FALLBACK`（ASCII 近似），"
                "或走 `build_cn_font.py --build --out <DIR>`（再 `--install <DIR>`） 补真字形"
            ))

        if g_soft:
            s_total = sum(len(v) for d in g_soft.values() for v in d.values())
            s_parts = []
            for (g_ch, g_cp), g_files in sorted(g_soft.items(), key=lambda kv: kv[0][1])[:5]:
                s_loc = " / ".join(
                    f"{f}:{','.join(str(n) for n in ns[:3])}"
                    for f, ns in sorted(g_files.items())[:2]
                )
                s_parts.append(f"`{g_ch}` U+{g_cp:04X} × {sum(len(n) for n in g_files.values())}（{s_loc}）")
            s_more = "；…" if len(g_soft) > 5 else ""
            findings.append((
                "P2", "pdf-glyph-degraded", f"{s_total} 处装饰符号 / {len(g_soft)} 类",
                "；".join(s_parts) + s_more
                + " —— 这些**装饰类符号**（emoji 等）字体无字形，渲染器已**按类降级为 `·`**"
                "（**不丢字**，但语义有损）。⚠️ 建议**改用文字**（正式投递件不应依赖 emoji 传义）；"
                "若确需保留符号形态 ⇒ 走 `build_cn_font.py --build --out <DIR>` 补真字形"
            ))

        for g_rel, g_lno_list in sorted(g_corrupt.items()):
            findings.append((
                "P2", "pdf-glyph-coverage", g_rel,
                f"数据损坏 U+FFFD × {len(g_lno_list)}（行 {','.join(str(n) for n in g_lno_list[:6])}）"
                " —— REPLACEMENT CHARACTER = 源文件某次写入时**字符已丢失**（非字形缺失）；"
                "须按上下文**复原原文**，改字形不解决"
            ))

    # ---- P2: 版式源一致性（种子分类 / 薄壳 ⊆ canonical / 落盘名映射 / 产物 ⊇ 真源） ----
    # v2.23.4（+ ）。识别「薄壳 / 真源」一律按**头部标记**，不按文件名清单
    # （硬编码清单在下一次重命名 / 新增种子时必失效）。
    fs_skill = find_manifest().parent.parent
    fs_seed_root = fs_skill / SEED_DIR_REL
    fs_seeds = sorted(fs_seed_root.glob("*.md")) if fs_seed_root.is_dir() else []
    fs_pack = _pack_output_names(fs_skill)
    if fs_pack is None:
        findings.append((
            "P2", "format-source-consistency", str(MODE_D_REL),
            f"读不到 §Pack 清单（定位串 `{PACK_SECTION_START}` … `{PACK_SECTION_END}`）"
            " —— 落盘名真源不可达 ⇒ 「种子声明 ↔ Pack 清单」交叉校验与"
            " `ghost-file-ref` 的落盘名豁免会一并静默失效（fail-loud）"
        ))
    fs_src = {}        # 落盘名 -> 真源 Path
    fs_owner = {}      # 落盘名 -> 声明者文件名
    fs_bad = []        # 声明行里的非数字前缀名
    for fs_p in fs_seeds:
        try:
            fs_body = fs_p.read_text(encoding="utf-8")
        except Exception:
            continue
        fs_hits = [m for m in FS_MARKERS if m in fs_body[:FS_HEAD_CHARS]]
        if len(fs_hits) != 1:
            findings.append((
                "P2", "format-source-consistency", fs_p.name,
                ("头部未标注类别 —— 三类标记（薄壳 / 内联真源 / 声明真源）须**恰有其一**"
                 if not fs_hits else "头部同时出现多个类别标记 —— 类别须唯一")
                + f"；判据 = 文件头部 {FS_HEAD_CHARS} 字符内出现三类标记之一（v2.23.4 起）"
            ))
            continue
        fs_kind = fs_hits[0]
        self_src = fs_p
        if fs_kind == FS_MARKER_LEGACY:
            # ② 薄壳：指针可达 + H2 ⊆ canonical
            fs_m = FS_CANONICAL_RE.search(fs_body)
            if not fs_m:
                findings.append((
                    "P2", "format-source-consistency", fs_p.name,
                    "薄壳未声明「版式唯一定义源」—— 无法定位 canonical（薄壳必须指向真源）"
                ))
                self_src = None
            else:
                fs_can = fs_skill / fs_m.group(1)
                if not fs_can.is_file():
                    findings.append((
                        "P2", "format-source-consistency", fs_p.name,
                        f"版式唯一定义源不存在 → {fs_m.group(1)}"
                    ))
                    self_src = None
                else:
                    try:
                        fs_can_h2 = _norm_h2_set(fs_can.read_text(encoding="utf-8"))
                    except Exception:
                        fs_can_h2 = None
                    fs_sh = _norm_h2_set(fs_body)
                    if fs_can_h2 is None:
                        pass
                    else:
                        fs_over = sorted(fs_sh - fs_can_h2)
                        if fs_over:
                            findings.append((
                                "P2", "format-source-consistency", fs_p.name,
                                f"薄壳 H2 越出 canonical：{' / '.join(fs_over[:4])}"
                                f"{' …' if len(fs_over) > 4 else ''}"
                                f" —— 薄壳只准留 canonical 的章节骨架（真源 {fs_m.group(1)}）；"
                                "确属新增章节请先加进 canonical"
                            ))
                    self_src = fs_can
        # ③a 落盘名声明（收集 + 唯一性）
        for fs_d in FS_DECL_RE.finditer(fs_body):
            for fs_n in re.findall(r"`([^`\n]+\.md)`", fs_d.group(1)):
                if not FS_OUTPUT_NAME_RE.match(fs_n):
                    fs_bad.append((fs_p.name, fs_n))
                    continue
                if fs_n in fs_owner and fs_owner[fs_n] != fs_p.name:
                    findings.append((
                        "P2", "format-source-consistency", fs_n,
                        f"落盘名被多个真源声明（{fs_owner[fs_n]} / {fs_p.name}）"
                        " —— 一个产物只能有一个真源，否则两份版式各自漂移"
                    ))
                    continue
                fs_owner[fs_n] = fs_p.name
                if self_src is not None:
                    fs_src[fs_n] = self_src
    for fs_f, fs_n in fs_bad:
        findings.append((
            "P2", "format-source-consistency", fs_f,
            f"落盘名声明含非数字前缀名 `{fs_n}` —— `mode_d`「落盘命名规则（v2.18.0 定论）」："
            "产物一律数字前缀，`XX_*` 只是模板文件名"
        ))
    # ③b 声明集合 ↔ mode_d §Pack 清单（双向）
    if fs_pack is not None:
        fs_only_seed = sorted(set(fs_src) - set(fs_pack))
        fs_only_pack = sorted(fs_pack - set(fs_src))
        if fs_only_seed or fs_only_pack:
            fs_parts = []
            if fs_only_seed:
                fs_parts.append(
                    f"种子已声明而 Pack 清单无：{' / '.join(fs_only_seed[:4])}"
                    f"{' …' if len(fs_only_seed) > 4 else ''}"
                )
            if fs_only_pack:
                fs_parts.append(
                    f"Pack 清单有而种子未声明：{' / '.join(fs_only_pack[:4])}"
                    f"{' …' if len(fs_only_pack) > 4 else ''}"
                )
            findings.append((
                "P2", "format-source-consistency", "落盘名映射",
                "；".join(fs_parts)
                + f"（声明 {len(fs_src)} / 清单 {len(fs_pack)}）"
                " —— 两处须双向一致；改哪一处取决于**谁是真源**"
            ))
    # ④ 产物 ⊇ 真源（`resume-outputs/{JD}/`，旧代际按日期豁免）
    fs_out_root = base.parent / "resume-outputs"
    if fs_out_root.is_dir():
        fs_prod_bad = []
        for fs_jd in sorted(p for p in fs_out_root.iterdir() if p.is_dir()):
            fs_date = fs_jd.name[:8]
            if fs_date.isdigit() and fs_date < RESUME_OUTPUT_GATE_FROM:
                continue      # 旧版式 / 旧命名代际（豁免面只允许收缩）
            for fs_art in sorted(fs_jd.glob("*.md")):
                if not FS_OUTPUT_NAME_RE.match(fs_art.name):
                    continue
                fs_ref = fs_src.get(fs_art.name)
                if fs_ref is None:
                    fs_prod_bad.append((fs_jd.name, fs_art.name, "落盘名未登记（无真源可对）"))
                    continue
                try:
                    fs_miss = _h2_missing(
                        fs_ref.read_text(encoding="utf-8"),
                        fs_art.read_text(encoding="utf-8"),
                    )
                except Exception:
                    continue
                if fs_miss:
                    fs_prod_bad.append((
                        fs_jd.name, fs_art.name,
                        f"缺真源章节 {' / '.join(fs_miss[:4])}"
                        f"{' …' if len(fs_miss) > 4 else ''}（真源 {fs_ref.name}）"
                    ))
        if fs_prod_bad:
            # 聚合一条，但**逐条给原因**（只印第一条的原因会把同类问题藏起来 ——
            # 承重测试实测：「缺章节」在前时，「未登记落盘名」的原因完全不可见）。
            fs_pairs = " ｜ ".join(f"{j}/{a} → {r}" for j, a, r in fs_prod_bad[:3])
            findings.append((
                "P2", "format-source-consistency",
                f"{len(fs_prod_bad)} 处产物与真源不一致",
                f"{fs_pairs}{' …' if len(fs_prod_bad) > 3 else ''}"
                f" —— 受检 = 目录名前缀 ≥ {RESUME_OUTPUT_GATE_FROM} 的实例"
                "（更早为旧版式 / 旧命名代际，豁免；豁免面只允许收缩）"
            ))

    # ---- P2: 投递定稿形态契约（v2.40.2 · final-shape-contract） ----
    findings.extend(_final_shape_findings(base))

    # ---- P2: 选定配色的可读性门禁（v2.40.2 · theme-contrast） ----
    findings.extend(_theme_contrast_findings(base))

    # ---- 输出 ----
    order = {"P0": 0, "P1": 1, "P2": 2}
    findings.sort(key=lambda f: (order[f[0]], f[1], f[2]))
    counts = {"P0": 0, "P1": 0, "P2": 0}
    for level, code, name, msg in findings:
        counts[level] += 1

    print()
    if not findings:
        print("✅ 校验通过：career-dna/ 与 manifest 完全一致，无污染。")
    else:
        current = None
        for level, code, name, msg in findings:
            if level != current:
                print(f"── {level} ──")
                current = level
            print(f"  [{code}] {name}")
            print(f"        {msg}")
        print()

    print("-" * 66)
    print(f"  P0 (污染，须处置): {counts['P0']}    P1 (不一致): {counts['P1']}    P2 (建议): {counts['P2']}")
    print(f"  已登记 {len(declared)} 项 / 根目录实见 {len(present)} 项")
    print("-" * 66)

    return findings


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "./career-dna"
    findings = validate(target)
    if findings is None:
        sys.exit(2)
    blocking = [f for f in findings if f[0] in ("P0", "P1")]
    sys.exit(1 if blocking else 0)


if __name__ == "__main__":
    main()
