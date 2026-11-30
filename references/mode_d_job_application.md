# Mode D: Job Application Mode（岗位投递模式）

> Aligns to: v2.24.0
## Trigger（触发条件）

用户提供以下任一信息：
- JD（Job Description）
- 职位描述
- 招聘链接
- 岗位要求

## Phase Routing（两阶段分流 v2.17.0）

Mode D 拆为 **两阶段 + 一道决策门**：**默认停在门后**（省钱优先），用户明确要材料才连跑。

| Phase | 名称 | 范围 | 产物 |
|---|---|---|---|
| **P1** | **Recon（侦察 · 报告层）** | Step 1 / 2 / **2.9** / 3 / 3.5 / 4 / 4.5a(TC Mapping) / 5 / 5.5 / 5.6 / 5.7 / 5.8 / 6 / 7 / 8 / **10.A-C** | `01_jd_match_report.md`（9 Part + 附录 A/B，**完整自足**）+ `career-dna/` 与 `knowledge/` 回写 |
| — | **Phase Gate（决策门）** | 无步骤，只有输出协议（见 §Phase Gate） | 决策摘要 + 三选项 |
| **P2** | **Build（材料生成 · token 主体）** | Step **4.5b(Identity Lock 重执行)** / 8.5 / 8.6 / 8.8 / 8.9 / 8.10 / 8.12 / 9 / 9.0 / 9.1 / 9.5 / **9.6** / X / **10.D** | Pack A/B/C/D 全部文件 + `deliverables/`（含 **9.6 作品集合册**） |

> **`Step 4.5a` / `Step 4.5b` 拆分（v2.18.0）**：本文件原有两个同名 `## Step 4.5:` 节 —— a = Transferable Capability Mapping 属 **P1**；b = Resume Identity Lock 属 **P2 入口（重执行）**。v2.18.0 已把**正文章节标题**同步为 `4.5a` / `4.5b`（此前只改了引用侧、标题侧未同步，导致 `§Step 4.5` 定位撞车）。**编号只做后缀区分，顺序不变**。

**分流规则（入口判定 · 词表）**：

| 用户话语 | 动作 |
|---|---|
| 「看看这个 JD / 分析一下 / 匹配度怎么样 / 帮我了解这家公司」 | **P1 only** → 出报告后停在 Gate |
| 「帮我投这个 / 生成简历 / 做材料包 / 出一份简历投 XX」 | **P1 + P2 连跑**（一步到位通道） |
| 「生成材料 / 继续 / 出 Pack B」且 `01` 报告已存在 | **P2 Resumption**（见 §Phase Gate 续跑规则） |
| **无法判断** | **默认 P1 only**（fail-safe）+ 一句话告知「如需材料请说『生成材料包』」 |

> **fail-safe 方向 = 省钱优先**（与 `R03` 的「无该赛道条目 → 禁角色标签、禁补写」同源：不确定时选保守侧）。
> **一步到位通道仍先落 `01` 报告再生成材料** —— 产物一个不少，只是不停下阻塞。
> **禁止**凭「用户以前要过材料」推断本次也要 —— 判定只看**本次**话语。

## Preconditions（前置条件）

`career-dna/` 目录必须已存在。如不存在，先执行 Mode A（Career DNA Build Mode）。

## Objective（目标 v1.4）

从 JD 关键词提取升级为 Talent Persona Inference（人才画像推理）。不仅分析 JD"要什么技能"，更要推理"要什么样的人、为什么招、怎样证明匹配"。

## Talent Intelligence Pipeline（人才智能分析管线 v2.17.0）

```
JD
↓
═════════════ Phase 1: Recon（侦察 · 报告层）═════════════
Step 1 Role Decomposition（岗位能力拆解）
Step 2 Hiring Intent Analysis（招聘意图分析）
Step 2.9 Appendix Generation（附录 A 术语速查 / 附录 B 公司背景尽调）
Step 3 Talent Persona Inference（人才画像推理）
Step 3.5 Skill Weight Analysis（能力权重分析）
Step 4 Evidence Expectation Analysis（证据需求分析）
Step 4.5a Transferable Capability Mapping（可迁移能力映射）
Step 5 DNA Match Analysis → Match Confidence / Track Validation
Step 5.5 Evidence Distance Analysis（证据距离 → D0-D4）
Step 5.6 Role Authenticity Inference（角色真实性 → HireProbability 的折扣因子）
Step 5.7 Recruiter Risk Funnel（招聘漏斗风险）
Step 5.8 Decision Score（0.7×Match + 0.3×HireProb）
Step 6 Targeted Discovery（定向证据发现 —— 向【用户】补证据，不是决策门）
Step 7 Application Strategy Decision → Pack A/B/C/D
Step 8 Career DNA Update（career-dna 唯一回写口）
Step 10.A-C Knowledge Update（Role / Skill Snapshot + Track Market Validation + 新赛道发现）
 └── 产物：resume-outputs/{YYYYMMDD}-{company}-{role}/01_jd_match_report.md（9 Part + 附录 A/B）
═════════════ Phase Gate（决策门）═════════════
 决策摘要 + 三选项（生成材料 / 只留报告 / 换策略）—— 详见 §Phase Gate
═════════════ Phase 2: Build（材料生成 · token 主体）═════════════
Step 4.5b Resume Identity Lock（【重执行】：从 07 锁身份 —— 身份锚点不可落盘，须在新上下文重建）
Step 8.5 / 8.6 / 8.8 / 8.9 / 8.10 / 8.12（证据路由 → 平台策略 → 策略选择 → 人味化 → 推荐/备选 → 叙事对齐）
Step 9 Capability-Driven Resume Generation（能力驱动简历生成）
 └── 9.0 Per-Experience Engine Loop（逐经历重构循环 → 逐段 E01-E04）
 └── 9.1 Resume QA Layer（QA-1~QA-4 四检 → 全部通过才输出）
Step 9.5 Delivery Finalization（opt-in：用户说「要投了」才净化 / 审核 / 导出 deliverables/）
Step X Boss Greeting Generation（Boss 打招呼语生成）
Step 10.D 投递索引登记（Status = Planned）
 └── 产物：Pack A/B/C/D 全部文件
```

> **`01` 报告是自足的**：P2 的全部输入都能从「`01` 报告 + `career-dna/` 文件」恢复 ——
> Skill Weight → Part 2.3｜Hiring Intent → 2.2｜Talent Persona → 2.4｜Capability Translation → Part 4｜
> Evidence Expectation → 4.1｜Track Validation → 3.4｜Portfolio → 8.6｜Greeting 素材 → 8.7｜Greeting 策略 → 8.1。
> 故 **P2 无需重跑 Step 1-7**（续跑规则见 §Phase Gate）。
> **v2.17.0 顺带修正**：旧图把 `Step 7` 标成「Career DNA Update」、`Step 8` 标成「Resume Generation」、`Step 9` 标成「Knowledge Update」——
> 与实际章节编号（7 = Application Strategy / 8 = Career DNA Update / 9 = Resume Generation / 10 = Knowledge Update）**整体错位一位**。本图按实际章节名重写。

---
## Step 1: Role Decomposition（岗位能力拆解）

### 目标

对 JD 进行深层次拆解，不仅识别技能标签，更要理解岗位的核心职能和期望责任级别。

### 拆解维度

从 JD 中分析：

| 维度 | 说明 | 示例 |
|------|------|------|
| **Core Functions（核心职能）** | 这个岗位在公司里承担什么角色 | 流程执行者 / 跨部门协调窗口 / 项目 Owner |
| **Responsibilities（核心职责）** | 具体的日常工作和关键任务 | 项目排期和进度管理 / 需求调研与对齐 / 团队协调 |
| **Expected Ownership（期望责任级别）** | 独立执行？带人？跨部门推动？ | Lead（独立负责完整项目）/ Support（辅助） |
| **Reporting Structure Hint（管理层级暗示）** | 向谁汇报？带不带团队？ | 向 VP 汇报 → 高级别 |
| **Scope Hint（范围暗示）** | 单项目？多项目？跨地域？ | 多项目并行 → 需要强资源协调能力 |

### 输出格式

```yaml
Role: [标准化 Role 名称]
Core Functions: [核心职能描述]
Responsibilities:
 - [职责1]
 - [职责2]
Expected Ownership: [Lead / Partial Lead / Support]
Management Scope: [带团队 / 独立执行 / 辅助]
Project Scope: [单项目 / 多项目 / 跨地域]
```

---

## Step 2: Hiring Intent Analysis（招聘意图分析）

### 目标

超越 JD 字面意思，推理公司真正的招聘动机——为什么招这个人？要解决什么问题？

### 分析维度

| 维度 | 说明 | 分析方式 |
|------|------|----------|
| **Explicit Requirements（显性要求）** | JD 明文写出的要求 | 直接提取 |
| **Implicit Requirements（隐性要求）** | JD 没写出但可推理的要求 | 从 JD 上下文 + Role Snapshot Trend + 行业常识推理 |
| **Business Context（业务背景）** | 招这个人的业务原因 | 从公司阶段（扩张？替补？新业务？）推理 |
| **Pain Point（痛点推断）** | 团队当前缺什么能力 | 从 JD 高频强调或特殊要求推理 |

### 输出格式

```yaml
Explicit Requirements: [显性要求列表]
Implicit Requirements: [隐性要求列表]
Business Context: [业务背景推理]
Pain Point: [团队痛点推断]
Hiring Reason: [新设岗位 / 替补离职 / 业务扩张 / 项目需求]
```

---

## Step 2.9: Appendix Generation（附录生成 —— 术语速查 / 公司背景尽调 v2.15.0）

### 目标

**两个附录，两种分寸，同一个判据 ——「是否随 JD 变」**：

| 附录 | 判据推论 | 分寸 |
|---|---|---|
| **附录 A** JD 专业名词 | 同 track 内**高度重复**（通用词每份都会撞） | **收窄准入 + 指针复用**（少写，不是写到别处） |
| **附录 B** 公司背景尽调 | **基本不重复**（每家公司的赛道 / 阶段 / 岗位位置都不同） | **每次必做 + 只分深度** |

**版式骨架**（表头 / 列头 / 占位符）见 `pack_templates/01_jd_match_report_template.md` 附录区 —— **本节只写生成规则，不重述版式**（避免多定义点）。

> ⚠️ 附录用 `附录 A/B` 命名，与 `Part 1-9` **正交** —— **不改 Part 编号、不进 Part 骨架**。

---

### A. 附录 A 生成（JD 专业名词）

**判据 = 「是否产生决策信息」，不是「是不是专业词」。** 三级准入：

| 级 | 准入判据 | 处理 |
|:--:|---|---|
| **A 级** 门槛判定型 | 该术语构成 JD **硬性要求 / 加分项** | **必写**，且必须有「用户现状」列（✓ / ⚠️ 可迁移 / ✗ 缺） |
| **B 级** 陌生领域扫盲型 | 用户对该 **track / 行业无背景**、术语构成理解障碍 | **仅该 track 首次出现时写一次** |
| **C 级** 纯释义型 | 该词**已出现在 Career DNA 的能力描述中** | **禁写** |

**C 级判据的执行方式（关键）**：查 `04_skill_graph.md` / `04b_transferable_capabilities.md` 的能力描述文本 ——
**Career DNA 就是「已知词表」**。凡其中已出现的词（如 5 年 QA 视角下的「功能测试 / 回归测试 / 测试用例」），解释它等于零增益。
→ **不新建术语库、不加闸门、不加维护钩子**（符合「不新增定义点」原则）。

**同 track 复用规则（根治「同 track 重复生成」）**：

1. 先检索 `resume-outputs/` 下**同 track** 的历史 `01_jd_match_report.md`（Track 字段 / 头部注释的 Track 标注）；
2. 有历史报告 → 附录 A 只写 **① 一行复用指针**（形如「通用术语已在 `resume-outputs/{先前日期}-{公司}-{岗位}/01 附录 A` 解释」）+ **② 本批新增术语**；通用词**不重抄**；
3. 无历史报告 → 按三级准入全量筛选，但**总条数 ≤20**。

**形态约束**：列宽 ≤3 列 ｜ ≤20 条（不含笔误对照）｜ 分组名按实际内容生成（禁留空组）｜ 笔误对照**独立成节**（它是 Part 1 逐字存档的配套，不属术语解释，故不计入 20 条）。

---

### B. 附录 B 生成（公司背景尽调）

**目的**：为投递决策补上**公司侧维度** —— 让用户判断「**这家公司值不值得去**」+「**这个岗位在这家公司意味着什么**」。

> **为什么每次必做**：投递是不可逆的时间投入（备材料 / 面试 / 可能的入职后不匹配），
> **单份 JD 恰恰是信息最少、风险最高的场景**。故**「条数」只决定深度，不决定做不做**。

#### B.1 边界（四处，禁止互相复制）

| 承载体 | 职责 |
|---|---|
| `13` §10.1 尽调三维度 | 查什么 / 从哪查（**通用清单**，不随 JD 变） |
| `01 Part 2.2` Business Context | **结论一行**（claim）→ 指向附录 B（evidence）；**反向禁止** |
| `01 Part 7` Decision Score | **投递建议**（Fit → Pack）—— 但**纯能力导向**，公司维度缺席 |
| **附录 B** | 本次查到了什么 + 由此推出什么（**论证**） |

> ⚠️ **附录 B 不产出第二个「投 / 不投」结论** —— 否则与 Part 7 重复，且可能相反。
> 末尾只写一行「**对 Part 7 的影响**」（加强 / 削弱 / 无关），**不改分数、不改 Pack**。

#### B.2 深度分级（取代「做不做」的开关）

| Tier | 何时 | 内容 |
|:--:|---|---|
| **Tier 1**（每次必有 · 下限） | **所有 JD 报告，含 Pack C/D** | 四项决策摘要（≈15 行） |
| **Tier 2**（值得深挖） | 满足任一升级条件 | Tier 1 + 五层调查 + 组织信号 + 四算子 + 口径冲突留痕 |
| **Tier 3**（同公司复投） | 同公司 ≥2 次投递 | Tier 2 + **时点对比**（上次 vs 本次变化） |

**Tier 1 四项**（缺一不可）：① 公司往哪走（三时态锚点**简版**，锚点缺一 → 写「阶段未定」）② 岗位在哪一层（基本盘 / 增长 / 故事）③ JD 组织信号（发布者 + ≥1 处信号）④ 对 Part 7 的影响。

**升级条件 → Tier 2**：同公司 / 同批次 ≥2 份 JD ｜ JD 与业务阶段有**需解释的关联**（转型 / 跨界 / 新业务线）｜ **外查判据命中**（见下）｜ 用户明确要求。

**「需外查」的可操作判据（v2.41.0 追加）** —— 以下**任一**成立 ⇒ Tier 2 **必须执行一次外查**（信源顺序：官网 → 应用商店 → 公开报道；对应 `13` §10.1「业务与产品」维度）：
1. **业务三问有 ≥1 问无法由 JD 页面自身闭合**：靠什么赚钱 / 主力产品是什么 / 产品处于哪一期；
2. **身份口径 ≥2 个名称，且 JD 内无法判定主从或解释其关系**（工商主体 / 品牌 / 产品名三名并存但页面已给出从属关系 ⇒ **不命中**）；
3. 用户明确要求外查。

**不外查也是预期结果**：Tier 2 由「口径冲突 / 增长期 / 同批次 2 份 JD」等**JD 自足**的条件触发时，五层信息可从页面内部闭合 ⇒ **不启动外查**，不算漏做，主色按下段写 `未获取（未外查 · JD 自足闭合）`。⚠️ **取色永远是外查的副产品，不得倒过来制造一次官网访问**；**Tier 1 恒不外查**。

**Tier 2 附加项 · 视觉标识（v2.40.2）**：查官网时**顺带记下主色 hex**（`#RRGGBB`）⇒ 供 **Step 9.4b 呈现层选择**使用。
- **只记色值，不取 logo / 不用企业字体**（商标红线）；**Tier 1 不做** ⇒ 不增加每包成本
- 记法：`主色 #4F46E5（官网取色 · 仅色值）`；取不到 ⇒ 写「未获取」，**不猜、不估**
- 该 hex **不参与任何评分或结论**，只作呈现层输入（与附录 B 的「论证」职责分离）
- **「未获取」必须标成因（v2.41.0 追加）**：三选一 —— `主色 #RRGGBB（官网取色 · 仅色值）` ｜ `未获取（未外查 · <原因>）` ｜ `未获取（已外查 · 官网未取到色值）`。**不标成因 = 分不清「没查」与「查不到」**，Step 9.4b 便无法判断是否值得走补查通道
- **取色不制造访问**：本段只定义「外查时顺带记什么」；**是否外查由上方判据决定**，不得因为「想要品牌色」而启动 Tier 2 或外查（**唯一例外** = Step 9.4b 的补查通道）

**兜底**：公司信息查不到时**允许写「未获取」**，但**必须显式写出**。
⚠️ **Tier 1 第 3 项（JD 自身信号）永不适用兜底** —— 零成本可得，缺席即失职。**这一条是「每次必做」能成立的前提**（否则退化为「查不到 → 不写 → 又变回条件触发」）。

#### B.3 查什么（5 层）与怎么推理（4 算子）—— 完整清单见附录区注释

- **5 层**：①身份 ②规模 ③财务 ④市场 ⑤**组织信号层**（★ 最高价值 —— 前四层靠外部检索（有成本 / 有时效），第⑤层**直接从 JD 读**：零成本、绝对准确、别人查不到）
- **4 算子**：① 三时态锚点法 ② 三层结构（「谁供养谁」）③ **JD 信号交叉印证**（前提认知：**JD 是组织的自白书**；五类信号 = 频率 / 时态 / 文本复制 / 发布者 / 内部矛盾）④ 否定性证据（**必须同时写反面**）
- **五条纪律**（红线）：每条判定挂锚点 ｜ 口径冲突并列留痕 ｜ 查不到写「未获取」｜ 只用公开信息 + JD 交叉印证 ｜ 数据标时点

> 具体字段表与信号读法见 `pack_templates/01_jd_match_report_template.md` 附录 B 区（唯一版式定义源）。

#### B.4 同公司复用（不建库）

同公司二次投递时：**复用上次附录 B 的公司侧事实层**（身份 / 规模 / 财务 / 市场）并改指针，
但 **Tier 1 第 2、3 项（岗位在哪一层 / JD 组织信号）每次必写** —— 它们**随 JD 变**，复用即错误。

> **不建 `knowledge/company_snapshots/`**：事实层重复一次的成本，低于新建资产层的维护成本 + 漂移风险。
> 升级判据：同公司投递 **≥3 次** 或需跟踪季度变化时，再评估。
> ⚠️ 与 `role_snapshot` 的分工：后者是**按岗位**（跨公司），公司快照是**按公司**（跨岗位）—— 二者**正交**，不可混用。

---

### C. 输出

- 附录直接追加在 `01_jd_match_report.md` **Part 8 之后**（不改 Part 编号）；
- 收尾自检按 `01` 模板「收尾检查」块执行（附录 A 条数 / C 级 / Tier 1 四项 / 锚点 / 无第二结论）；
- **不新增闸门** —— 附录落在 `resume-outputs/`（**非 Career DNA SSOT**），现有 `validate_career_dna.py` 扫 `career-dna/`，扩展扫描范围成本 > 收益。

---

## Step 3: Talent Persona Inference（人才画像推理）

### 目标

基于 Role Decomposition + Hiring Intent + Role Snapshot，推理出理想候选人的完整画像——不只是一串技能，而是一个有职业背景、有典型经历、有特质的人。

### 推理维度

| 维度 | 说明 |
|------|------|
| **Ideal Candidate（理想候选人）** | Natural-language 描述：什么样的人？ |
| **Career Background（职业背景）** | 典型来自什么行业、什么岗位、几年经验 |
| **Typical Experience（典型经历）** | 应该经历过什么项目、做过什么角色 |
| **Preferred Traits（偏好特质）** | 独立性强？沟通力强？推动力强？ |

### 输出格式（Human-readable 自然语言输出, not keyword list 非关键词列表）

```yaml
Ideal Candidate:
 "具有 [核心经验/能力]，能 [面对对象或场景]，具备 [关键能力A] 与 [关键能力B] 的 [人才类型]"
Career Background:
 - 来自 [行业]
 - [N] 年以上 [领域] 经验
Typical Experience:
 - [典型经历1]
 - [典型经历2]
Preferred Traits:
 - [特质1]
 - [特质2]
```

---

## Step 3.5: Skill Weight Analysis（能力权重分析 v1.4.1）

### 目标

从 JD 措辞、Role Snapshot 频率、行业常识三个维度推理各能力的相对重要性，输出带权重的能力列表。

### 推理三维度

| 维度 | 权重来源 | 评分逻辑 |
|------|----------|----------|
| **JD 措辞优先级** | JD 文本 | "必须/要求" > "优先" > "熟悉/了解"；首段出现 > 中段 > 尾段 |
| **Role Snapshot 频率** | `knowledge/role_snapshots/{role_name}.md` Skill Frequency | 频率 ≥ 80% → 3pt, 50-80% → 2pt, < 50% → 1pt |
| **行业常识** | 基于 Evidence Expectation 推理 | Critical Evidence 对应的能力自动 +1pt |

### 输出格式

```yaml
Skill Weights:
 - 能力: [能力项A]
 Weight: [35%]
 Reasoning: JD 高频出现 + Role Snapshot 频率 [90%] + Critical Evidence 对应
 - 能力: [能力项B]
 Weight: [25%]
 Reasoning: JD 明确要求（必须）
 - 能力: [能力项C]
 Weight: [20%]
 Reasoning: Role Snapshot 频率 [75%]
 - 能力: [能力项D]
 Weight: [10%]
 Reasoning: JD 提及但非核心
```

### 用途

- Step 5 DNA Match 时：Gap 按能力权重加权评分（Critical + 高权重缺失 = 严重 Gap）
- Skill Graph Gap 优先级排序：权重越高的能力，Evidence Count = 0 时越致命
- 未来 v1.5 Skill Mapping（技能映射引擎）：直接使用权重表作为映射输入

---

## Step 4: Evidence Expectation Analysis（证据需求分析 v1.5.2 内部推理）

### 目标

从 Talent Persona 反向推理面试官期望的证据类型。**v1.5.2 不单独写入报告 Part 5**（与 Evidence Mapping 3.5 重复），作为 Step 5 DNA Match 中 Evidence Quality 评定的内部推理依据。

### 推理维度（v1.4.1 结构化 / v1.5.2 Internal Use Only）

### 目标

从 Talent Persona 反向推理——面试官会问什么来验证候选人？简历和面试中需要展示什么证据？

### 推理维度（v1.4.1 结构化）

| 维度 | 说明 |
|------|------|
| **Critical Evidence（关键证据）** | 必须在简历/面试中展示的证据，缺一不可 |
| **Expected Ownership（期望责任级别）** | 该证据应展现的责任层级：Owner(独立负责) / Lead(主导) / Support(辅助) |
| **Expected Scope（期望范围）** | 该证据应展现的影响范围：Global(跨组织) / Department(跨团队) / Team(团队内) |
| **Expected Impact（期望影响）** | 该证据应展现的业务影响类型：Revenue / Efficiency / Delivery / Quality |
| **Expected Stories（预期案例）** | 面试官可能问的项目案例类型 |
| **Evidence Risks（证据风险）** | 用户可能缺乏的证据区域，附关联能力权重 |

### 输出格式（v1.4.1 结构化）

```yaml
Critical Evidence:
 - 证据项: [能力项A]
   Importance: Critical
   Expected Ownership: Lead
   Expected Scope: Department
   Expected Impact: Efficiency
   Interview Question: "[针对该能力项的面试追问示例]"
 - 证据项: [能力项B]
   Importance: High
   Expected Ownership: Owner
   Expected Scope: Global
   Expected Impact: Revenue
   Interview Question: "[针对该能力项的面试追问示例]"
Expected Stories:
 - 案例类型: [案例类型A] → 期望 Ownership: Lead / Scope: Department
 - 案例类型: [案例类型B] → 期望 Ownership: Owner / Scope: Global
Evidence Risks:
 - 证据薄弱区域: [薄弱区域A] → 缺失影响: High（对应能力权重 [35%]）
 - 证据薄弱区域: [薄弱区域B] → 缺失影响: Medium（对应能力权重 [20%]）
```

**Evidence Scoring Rule（证据评分规则）**：
- Ownership (Owner=3, Lead=2, Support=1) + Scope (Global=3, Dept=2, Team=1) + Impact (Revenue=3, Efficiency=2, Delivery=2, Quality=1) = Evidence Score
- ≥7pt = Strong Evidence / 4-6pt = Moderate / ≤3pt = Weak

---

## Step 4.5a: Transferable Capability Mapping（可迁移能力映射 v2.3）

**目标**：将 JD 要求的岗位语言映射到用户的实际能力。

**流程**：
1. 提取 Step 2 Role Decomposition 中 JD 要求的核心能力
2. 查询 `knowledge/role_snapshots/{role}.md` 的 Role Capability Model
3. 调用 `career-dna/04b_transferable_capabilities.md` 查找匹配项
4. 对每个 JD 能力输出匹配结论：
 - Direct：用户有此能力的直接 Transferable Keywords
 - Adjacent：用户能力通过 Transferable 可转换，记录转换路径
 - Missing：用户无此能力且无相邻能力可转

**输出**：写入 JD Match Report Part 4 Evidence Matrix 的 Capability Match 列。

---

## Step 4.5b: Resume Identity Lock（简历身份锁定 v2.6）

> **Phase：P2 入口前置动作（重执行）** —— 身份锚点（本节输出）**不是可落盘产物**，而是后续步骤的锚点，
> 故 P2 续跑时**必须在新一轮上下文里重新执行本节**（读 `07_career_identity.md` 锁身份，成本极低）。
> P1 阶段在 Step 5 之前执行过本节，那是为 Match 判定服务；**P2 重执行是为生成服务**，两者不互替。

### 目标

在进入 DNA Match 和简历生成流程之前，从 `07_career_identity` 强制锁定职业身份。**后续所有步骤（Step 5-10）的简历生成必须以本步骤的身份为唯一锚点。**

### 输入

| 来源 | 提取内容 |
|------|------|
| `07_career_identity` Layer 1 | Professional Identity |
| `07_career_identity` Layer 2 | Career Positioning（Primary） |
| `07_career_identity` Layer 5 | Non-Positioning Statement（**读取时须剔除 Layer 2 已收录的方向**） |

### 输出

```yaml
Resume Identity Lock:
 职业身份: [07 Layer 2 Primary Positioning]
 禁止表达: [07 Layer 5 中未被 Layer 2 收录的条目] # = Layer 5 ∖ Layer 2
 并行方向: [已被 Layer 2 收录、因而解禁的方向] # 可为空
 身份来源: 07（禁止从 Timeline / 岗位历史推导）
```

> **K4 交叉指针（v2.19.0）**：本结构与 `references/online_profile_generation.md` §Identity Resolution
> 是**同一身份**在两个渠道的应用（本处 = ATS 简历渠道，那里 = Online Profile 渠道）。
> **定义在 `07`**（头部已声明「07 是 Identity 的唯一定义源」），两处均为**渠道级应用** —— 刻意不合并，
> 依据 `references/output_contracts.md` 的跨渠道边界（「共享 = Identity 07」）。

### 方向冲突探针（v2.20.0 · 与 G5 同构）

**触发**：本次 JD 的目标角色（或职能方向）**∈ Layer 5 非定位清单** 且 **∉ Layer 2 任一位置**。

**判定口径（v2.21.0）**：`∈ Layer 2` **一律按 `07` Layer 5 各条的「收录于 Layer 2」标注读取**
（标 `none` ⇒ ∉ Layer 2；标某 Layer 2 条目名 ⇒ ∈ Layer 2），**不做词元 / 子串比对**。
标注缺失或有疑 ⇒ **一律按 ∉ Layer 2 处理（即触发探针）** —— 存疑默认触发，与 default-open 同向。

**动作**：**停下并向用户显式呈现四选一 —— 默认不继续（禁止静默降级）**。

| 选项 | 含义 | 机制 |
|:--:|---|---|
| ① 照此生成 | 认可当前定位 | 身份层维持现状，继续 Step 5-10 |
| ② **纳入 Layer 2（并行）** | 该方向升为 Secondary / Emerging | 用户确认后走 **Mode B** 更新 `07`；**本次生成暂停** |
| ③ 单次例外（试点） | 仅本次 JD | **会话级**例外，不落盘 `07`，生成后即失效 |
| ④ 走 Mode B（转轨） | 认真转做该方向 | 转 Mode B 正式调整 `07` + 赛道文件 |

**禁止**：自动替用户选择｜自动改写 `07`｜静默按①继续。

**意图四态 → 机制映射**：

| 态 | 话语信号 | 机制 | 落 DNA |
|:--:|---|---|---|
| **I1 侦察** | 「看看 / 匹配度 / 分析」 | 只出 P1 报告（`01` 是分析非自述，Layer 5 **不参与**） | 无 |
| **I2 试点** | 「就投这一个试试」 | 单次例外（③） | 无（会话级） |
| **I3 并行** | 「也在考虑 X，但 Y 继续」 | 纳入 Layer 2（②）→ 禁令失效、主定位不动 | 轻改（+1 条） |
| **I4 转轨** | 「我要转做 X」 | Mode B 正式调整（④） | 正式改 |

> **默认开放（default-open）**：未被用户**显式排除**的方向 = 可投；**举证责任在「排除」侧**。

### 硬约束

- 简历中的「职业定位」「个人总结」「核心能力」必须以本步骤的身份为唯一来源
- 禁止从 Timeline 的岗位频次推导职业身份
- 禁止从 JD 反推「我应该是什么身份」
- 07 Layer 5 中列出的原始岗位，**在其方向未被 Layer 2 收录时**，不得出现在简历的身份表达层
 （仅可作为事实信息在「公司·岗位」行出现；**已被 Layer 2 收录的方向不受此限**）

> **Fail-safe（v2.21.0）**：若 `07` Layer 2 **缺失、为空、或含 `[待声明]`** ⇒
> **停下询问用户**（复用方向冲突探针形态），**禁止从 Layer 1 / Timeline / JD 代填身份锚点**（违 `R01` / `R02`），
> **禁止静默降级**。

### Identity Lock vs Role Tailoring（v2.6）

Resume Identity Lock 锁定的是「职业身份的核心名词」，不是简历上的每一个字：

- **锁定**：Career Positioning 的核心词（如 "项目管理"、"交付驱动"）
- **不锁定**：JD 适配的修饰语（如 "技术背景的" + JD 岗位名）
- **不锁定**：「求职意向」行（直接填 JD 岗位名，不填 07 Positioning）
- **不锁定**：经历描述中 JD 关键词的自然融入

规则：身份核心名词来自 07，语境措辞来自 JD，经历证据来自 03/04b。三层各司其职。

---

## Step 5: DNA Match Analysis（基因库匹配分析 v2.6）

### 目标

将 Talent Persona + Evidence Expectation 与 Career DNA 交叉比对，输出匹配度。v2.6 输入新增 Step 4.5b Resume Identity Lock → 约束匹配解释方向（身份核心名词不可由 Timeline 覆盖）。

### 读取的数据源

- `career-dna/04_skill_graph.md` — 能力图谱
- `career-dna/03_projects.md` — 项目资产
- `career-dna/05_story_bank.md` — 故事库
- `career-dna/07_career_identity.md` — 职业身份
- `career-dna/10_career_tracks/{track}.md` — Career Track
- `career-dna/02_timeline.md` — 职业轨迹
- `knowledge/role_snapshots/{role_name}.md` — Role Snapshot

### 匹配维度（v1.5.2 升级为 4 维度）

| 匹配维度 | 权重 | 说明 |
|----------|------|------|
| **Hard Requirement Match（硬性要求匹配）** | 40% | 学历/语言/证书/年限 — 逐项给分 0-100（v1.5.3 颗粒化），终结 ✓/△/✗ 三值判定 |
| **Experience Match（经验匹配）** | 30% | 行业/场景/角色重叠度 — Career Background vs Ideal Candidate |
| **Capability Match（能力迁移匹配 v1.5.4）** | 20% | D0=100% / D1=85% / D2=65% / D3=40% / D4=0%（v1.5.4 升级：五级证据距离替代 Direct/Adjacent/Missing） |
| **Industry Match（行业匹配）** | 10% | 同行业/同客户群/同业务场景 — 从 Role Snapshot Industries 判定 |

**Hard Requirement 评分逻辑（v1.5.3 颗粒化）**：
逐项给分 0-100，替代旧的 ✓/△/✗ 三值判定。每项附「扣分来源」说明。

扣分规则：
- 头衔不匹配但经验存在 → 扣 20-30（Adjacent-style）
- 年限差距 → 按比例扣（差1年扣10-15）
- 证书缺失但能力存在 → 扣 10-20
- 完全缺失 → Score = 0

最终 Hard Requirement Match = ∑(各项 Score) / 项数。

**学历门槛判定口径（配合 `01_profile` 教育背景的「层次」列）**：

| JD 表述 | 判定依据（只读「层次」/「学历性质」，**禁读校名**） | Score |
|---|---|:--:|
| 「211/985/双一流 **优先**」 | 普通本科 ⇒ 该项**不加分、也不判淘汰** | **60** |
| 「211/985/双一流 **必须**」 | 普通本科 ⇒ 明确标注「不达标」 | **30**（留沟通余地，不归零） |
| 「统招 / 全日制本科」 | 读「学历性质」标注 | 满足 100 / 未标注 70 |
| 「硕士及以上」 | 学历层次 = 本科 ⇒ 该项不达标 | 0 |
| **未提学校/学历门槛** | —— | **不产生该评分项**（禁自行加分） |

> ⚠️ **禁用校名判分**：`01_profile` 已按 PII 隔离移除校名。若某 JD 必须知道"具体哪所学校"才能判 ⇒ 说明该项**本就不可精确判**，按上表保守给分，**不要反过来向用户索取校名**。
> 依据：JD 的学历门槛是**档位判断**（够不够线），不是"学校优劣评价"；「优先」给 60 而非 0，因为多数「211/985 优先」属 HR 模板，实际权重低于年限/经验维度。

### Match Confidence 计算（v1.5.6 公式+扣分收紧）

**Match Confidence = Evidence Count(30%) + Evidence Quality(30%) + Direct Relevance(25%) + Evidence Stability(15%)**

| 分量 | 计算方式 | 扣分条件 |
|------|----------|----------|
| **Evidence Count（证据数量）** | (可用证据项数 / 总匹配能力数) × 100 | 总能力 < 3 项 → 直接扣 20 |
| **Evidence Quality（证据质量）** | (High×100 + Medium×60 + Low×30) / 总数 | Low 占比 > 50% → 直接 -15 |
| **Direct Relevance（直接相关性）** | D0+D1 占比（>50%=85 / 30-50%=65 / <30%=45） | D3+D4 > 60% → 直接 -10 |
| **Evidence Stability（证据稳定性）** | 核心能力跨项目频次（3+=90 / 2=65 / 1=40） | 最高频次能力 ≠ 最高权重能力 → -5 |

> Evidence Stability 替代 Market Validation。全部基于 DNA 内部证据。

### Track Validation 计算（v1.5.2 新增）

三角验证链路：用户 ↔ Track ↔ JD

- **DNA→Track**: 取 `10_career_tracks/{track}.md` 的 Track Confidence
- **Track→JD**: Track Core Skills 在 JD 中的覆盖比例（覆盖数/总数）
- **Triangulated**: 两段均 ≥ 70 → Strong / 一段 < 70 → Moderate / 两段均 < 70 → Weak

### 写入文件

`resume-outputs/{YYYYMMDD}-{company}-{role}/01_jd_match_report.md`

> **版式实体模板**：`references/pack_templates/01_jd_match_report_template.md`（9-Part 骨架 + 表格列头 + 字段占位）。01 报告所有 Part 内容由本 Step + 后续 Step 逐步填充；模板只锁版式、不锁内容。全 Pack 模板索引见 `references/pack_templates/README.md`。

---

## Step 5.5: Evidence Distance Analysis（证据距离分析 v1.5.4）

### 目标

替代 v1.4.4 的 Direct/Adjacent/Missing 三值分类，升级为 D0-D4 五级证据距离。解决"两个 Adjacent 距离完全不同但都被标为 Adjacent"的问题。

### 距离等级

| 级别 | 等级含义 | 判定条件 | 内部映射 | 需附依据 |
|:--:|------|------|:--:|:--:|
| **D0** | Strong Direct（强力直接） | JD能力=DNA能力（同岗位同名） | 100 | |
| **D1** | Functional Equivalent（职能等同） | 同职责/不同岗位（核心流程一致） | 85 | 职责分析 |
| **D2** | Transferable Evidence（可转移） | 同能力域/不同场景（方法论相同） | 65 | 场景对比 |
| **D3** | Inferential Evidence（推理证据） | 推理映射（需解释为什么） | 40 | 必须附推理 |
| **D4** | No Evidence（无证据） | 无证据或 Speculative | 0 | |

**升级规则**：
- D3 必须附推理依据（1-2句），否则强制降为 D4
- D0-D4 为对外展示等级名，百分数不直接对用户展示
- Speculative Match 禁止规则不变

### Evidence Coverage 计算（v1.5.3 + v1.5.4 升级）

对每个 JD 能力拆分子证据项，分别判定 D0-D4，汇总计算：

```
Coverage = (D0子证据数×100 + D1×85 + D2×65 + D3×40 + D4×0) / 总子证据数
```

### 输出

写入 `01_jd_match_report.md` Part 4 Evidence Distance Mapping 表。

### Evidence Strength 判定（v1.5.5 新增）

> **唯一定义源（v2.19.0）**：本节的「评分维度 + 映射规则 + 联动规则」是 **Evidence Strength 评分口径的唯一定义源**。
> `assets/templates/career-dna/03_projects.md` 的 `### Evidence Strength` 表只承载**结果**，口径以本处为准。
> （沿用本项目既有惯例：规则唯一定义源在 mode_d，版式/资产侧只放结果或指针。）

#### 目标

在 Distance 映射完成后，评估每条证据的强度——能不能进主简历？能不能打面试？

#### 评分维度

| 维度 | 说明 |
|------|------|
| Ownership（主导程度） | 主导=2pt / 参与=1pt / 无=0pt |
| Scope（覆盖范围） | 跨团队=2pt / 单团队=1pt / 单人=0pt |
| Impact（结果影响） | 有量化=2pt / 有过程=1pt / 无=0pt |
| Recency（时效性） | 1年内=2pt / 1-4年=1pt / 4年+=0pt |
| Relevance（相关性） | 直接=2pt / 间接=1pt / 不相关=0pt |

#### 映射规则

- 总分 9-10 → Strength 5：主简历主证据，面试开场故事
- 总分 7-8 → Strength 4：简历可写，适合补强
- 总分 5-6 → Strength 3：面试补充，不作主打
- 总分 3-4 → Strength 2：内部参考，不建议写进简历
- 总分 1-2 → Strength 1：极弱证据
- 总分 0 → Strength 0：不写

#### 联动规则

- Strength 5 证据 → 优先进入 Interview Pack 开场故事
- Strength ≤ 2 → 不进入主简历，仅内部参考
- **Evidence Strength 不进入 Match Score 公式**，仅影响材料投放策略

#### 输出

写入 `01_jd_match_report.md` **Part 4.2 Evidence Matrix 的 `Strength` 列**。

> **v2.18.0 澄清**：历史上曾有独立的 `Part 4.5 Evidence Strength Mapping` 节，已在早期版本**合并进 Part 4**（独立映射表删除、仅保留 Strength 规则）。canonical Part 4 现存 `4.1 / 4.2 / 4.3`，**无 4.5** —— 故落点为 4.2 的 Strength 列。

### 输出格式

以下情况**强制归入 D4，不可建立任何 Distance**：

| 拒绝类型 | 示例 |
|----------|------|
| 跨行业跳跃（行业不相关） | 客服经验 → 架构师职责 |
| 无证据关联（无项目支撑） | 财务经验 → Unity 开发 |
| 领域无交集 | 设计经验 → DevOps |

---

## Step 5.6: Role Authenticity Inference（角色真实性推理 v1.5.4）

### 目标

判断用户的职业身份与 JD 岗位的接近程度。招聘先看"你是谁"，再看"你做过什么"。

### 判定逻辑

1. 提取用户在 `07_career_identity.md` 和 `02_timeline.md` 中的最近岗位头衔
2. 与 JD Role 对比：
 - 同岗位 → Level A (90+)
 - 同域不同岗 → Level B (70-89)
 - 跨域可迁移 → Level C (40-69)
 - 跨赛道 → Level D (0-39)
3. 根据 Track Confidence 和 Evidence Distance D0/D1 占比微调 ±10

### 输出

写入 `01_jd_match_report.md` Part 5（含 Authenticity Assessment + Hire Probability 修正）。

---

## Step 5.7: Recruiter Risk Funnel（招聘漏斗风险 v1.5.4）

### 目标

预测候选人在招聘 4 阶段中的通过风险，回答"为什么投了没面试"。

### 判定逻辑

| 阶段 | 判定依据 |
|------|----------|
| **ATS** | Hard Requirement Coverage — < 70% → High Risk |
| **HR** | Role Authenticity Level — C/D → High, B → Medium |
| **Hiring Manager** | Evidence Distance D2+D3 占比 — > 40% → High |
| **Offer Committee** | Gap Priority P0 数量 — ≥ 2 → High |

### 输出

写入 `01_jd_match_report.md` Part 6（含风险评估表 + 阶段对策）。

---

## Step 5.8: Decision Score（决策评分 v2.16.0 —— 本步是评分规则的唯一定义源）

### 目标

不只看"匹配度"，更看"值不值得现在投"。全部因子来自 JD+DNA。

### 公式（v2.16.0 改写）

**Decision Score = 0.7 × Match + 0.3 × HireProbability**

展开（代入 `HireProbability = Match × Role Authenticity / 100`，见 Step 5.6）：

**Decision Score = Match × (0.7 + 0.3 × Role Authenticity / 100)**

- Match = Part 3.2 Overall Match Score（0-100）
- Hire Probability = Match × (Role Authenticity / 100)（来自 Step 5.6）
- Role Authenticity = `Role Authenticity Inference` 的 Level 对应分值（A 90+ / B 70-89 / C 40-69 / D 0-39）

**语义**：把 Match 按「**用户的职业身份与 JD 岗位的接近程度**」加权 —— 身份越接近，折扣越小：

| Role Authenticity | 折扣系数 | Decision |
|:--:|:--:|---|
| 100%（同岗位 · Level A 顶格） | 无折扣 | = Match |
| 75%（同域不同岗 · Level B） | ×0.925 | 0.925 × Match |
| 50%（跨域可迁移 · Level C） | ×0.85 | 0.85 × Match |
| 0%（跨赛道 · Level D） | ×0.70 | 0.70 × Match |

> **术语澄清（v2.16.0）**：`Role Authenticity` 指的是「**用户的职业身份与 JD 岗位的接近程度**」（Step 5.6，Level A-D），**不是**「岗位真实性 / 该 JD 是否虚假」。本步折扣语义据此表述，勿反向解释为「招聘意图真伪」。

**无附加项、无常数项** → 档位阈值恢复语义：**≥80 强烈建议投 / 60-79 建议投 / <60 谨慎**。

### Factor Types（因子类型 v2.16.0）

| 类型 | 含义 | 本版因子 |
|------|------|----------|
| **Core（核心项）** | 直接参与计算的基础分 | Match Score（权重 70%） |
| **Multiplier（乘数项）** | 以 Match 为基础做乘法修正 | Role Authenticity（经 HireProbability 进入，权重 30%） |
| **Additive（加分项）** | **v2.16.0 废除 —— 本版已无 Additive 因子** | — |

### Additive 废除原因（三项各有归属，剥离不丢信息）

| 原因子 | 病 | 信息归属 |
|---|---|---|
| **Language** | **双计**（`Hard Requirement Match` 40% 说明中已含「语言」且逐项给分，Decision 再 +10）+ **白送**（JD 未提外语仍 +10 —— 实测 7 份无外语要求 JD 全部加满） | `Hard Requirement Match` **独占**（逐项颗粒化，精度高于「全给 / 全不给」的开关） |
| **Industry** | **双计**（`Match` 4 维度已含独立维度 `Industry Match 10%`）+ **口径矛盾**（Match 说「部分相关 45」/ Decision 说「无关 0」） | `Industry Match` **独占**，口径矛盾随之消失 |
| **Location** | **零方差**（实测 12/12 全 +10，方差 0.00）= 常数项，不改变排序、只平移分数 | 筛选阶段已完成（用户只投目标城市），无需二次计分 |

> **常数项的实质危害不是排序错乱，而是绝对档位失准**：Location + Language = 20 分常数 → **实际门槛从 60 降到 40**。
> 实证：`Match 63 / HireProb 35` → 能力侧 `0.5×63 + 0.25×35 = 40.25`，靠 +20 凑到 60.25 即判「建议投」。

### Situational Factors（情境因子 —— 展示项，不参与判定）

三项剥离后改为 **Label 展示**（**非 Score**，仅作 tie-breaker 与投递成本提示）：

| 因子 | 展示形式 | 依据来源 |
|---|---|---|
| Location | 「同城 ✓」/「异地（需考虑搬迁 / 通勤）」 | 不量化 |
| Language | 「JD 要求 + 已达标」/「涉外增量优势」/「不相关」 | 要求部分归 `Hard Requirement Match` |
| Industry | 「同行」/「相邻」/「无关」 | 归 `Match` 的 `Industry Match` |

**硬约束**：情境因子**不得折回总分、不得参与档位判定、不得给分值位**。
（这是「加列 / 加字段必须同时加维护钩子」的反向应用：既然它不参与判定，就不该拥有分值。）

### 输出

写入 `01_jd_match_report.md` Part 7 —— **必须展示 `Match × Role Authenticity` 拆解**（Part 7 版式见 `references/pack_templates/01_jd_match_report_template.md`，**本步为规则唯一定义源，该模板为版式唯一定义源**）。

> **v2.16.0 起不再要求展示「剔除附加项后的纯能力盘面」** —— 新公式下已无附加项可剔。改为强制展示 `Match × Role Authenticity` 拆解。

---

## Step 6: Targeted Discovery（定向证据发现）

**目的**：基于 Evidence Expectation 的 Evidence Risks 和 DNA Match 的 Gaps，定向追问。

**规则**：
- 只追问 3-10 个高价值问题
- 优先追问 Critical Evidence 覆盖缺失
- 利用 Talent Persona 提供的 Preferred Traits 作为追问方向

详细规则见 `references/targeted_discovery.md`。

---

## Step 7: Application Strategy Decision（求职策略决策 v1.5.1）

### 目标

基于 Overall Match Score + Capability Translation 结果，判定求职策略，选择对应的 Package。

### 策略判定

| Strategy（策略） | Match Score | 适用场景 | Package |
|------------------|-------------|----------|---------|
| **Strong Fit（强匹配）** | ≥ 80 | Persona + Evidence + Capability 三项均高 | Pack A |
| **Moderate Fit（中等匹配）** | 60-79 | 两项以上中等，有可补强的 Gap | Pack B |
| **Stretch Fit（拉伸匹配）** | 40-59 | Adjacent 占比高，跨方向转岗申请 | Pack C |
| **Weak Fit（弱匹配）** | < 40 | 匹配度极低，不建议直接投递 | Pack D |

### 边界升级/降级规则

- Adjacent 占比 > 60% 且 Match Score ≥ 40 → **升为 Stretch Fit**
- Missing 中含有 Skill Weight > 30% 的 Critical 缺失 → **降一档**
- 用户已明确"只投这个方向" → 不降档

### 策略输出

写入 `resume-outputs/{YYYYMMDD}-{company}-{role}/01_jd_match_report.md` **Part 3.1 Match Summary** 的两个字段：

```yaml
Application Strategy（求职策略）: Strong Fit / Moderate Fit / Stretch Fit / Weak Fit
Package（生成包）: Pack A / B / C / D
```

---

## Step 8: Career DNA Update（职业资产回写）

同 v1.3 逻辑，新增 v1.4 更新：
- 更新 `10_career_tracks/{track}.md` 的 **Market Validation / Matched Hiring Intent / Evidence Strength**

**写入契约（v2.10.0）**：本步骤是 Mode D 唯一允许回写 `career-dna/` 的环节，且只能更新**已登记文件**（清单见 `assets/career_dna_manifest.json`）。若 Targeted Discovery 挖出的是「跨 JD 通用的面试战术」，回写到 `13_interview_narrative_strategy.md`；若是「本次 JD 专用策略」，留在 `resume-outputs/{JD}/`，**不得**在 career-dna 根目录新建文件。

⚠️ **回写 13 的硬边界**：**只允许改 Part 4-12（手写区），禁止覆盖 Part 1-3（派生区）** —— 派生区是从 07/02/05/03/04b 推导出来的，手工改写会在下次刷新时被覆盖，或直接造成口径冲突。回写后运行 `python3 scripts/validate_career_dna.py <career-dna目录>` 自检：报 P1 `derived-part-drift` = 分区标题丢失（手写区被吃掉）；报 P1 `undeclared-part` = 有 Part 未登记入 manifest。**不得在 13 里新建未登记的 Part**。

---

## Phase Gate（决策门 v2.17.0）

> **本段是 Gate 协议的规则唯一定义源**；`SKILL.md` 与 `references/output_contracts.md` 只写指针，不复制本协议。

P1 结束（`01` 报告落盘 + Step 8 / 10.A-C 回写完成）后，**必须停下**并输出以下三段，然后等待用户决策：

```
① 决策摘要（约 5 行）
 Match {score} / HireProbability {x} / Decision {档位}
 一句话结论：建议投 / 谨慎 / 不建议
 建议 Pack：Pack {X}（{N} 个文件）—— 依据 01 Part 8 Application Advice

② 可选动作（三选一）
 (a) 生成 Pack {X} ← 默认推荐，回「生成材料」即可
 (b) 只保留报告，不生成材料
 (c) 换策略生成（如 Match 建议 Pack B，改做 Pack C / 只要 gap_analysis）

③ 一个提示（条件出现）
 若 Step 6 有未回填的追问 → 「生成材料前建议先补答 {N} 个问题，否则简历会带 [待补充]」
```

**禁止**在 Gate 处重复 Part 1-9 的论证、重复一次「投 / 不投」结论（与附录 B 的边界纪律同源：**一个结论只出现一次**）。

### 续跑规则（防重跑 · 幂等）

**状态载体 = 文件系统**（不引入新状态文件）：

| 判定 | 依据 |
|---|---|
| P1 完成 | 存在 `resume-outputs/{YYYYMMDD}-{company}-{role}/01_jd_match_report.md` |
| P2 已启动 | `application-tracker/01_application_index.md` 存在该 Company + Role 行（由 Step 10.D 登记） |
| P2 完成 | 该 Pack 应产出的文件齐备（对照 `references/output_contracts.md` 清单） |

1. 用户二次说「生成材料 / 继续 / 出 Pack B」→ 识别为 **P2 Resumption**：**先读已有 `01` 报告**作为输入，**禁止重跑 Step 1-7**
2. **仅当**用户显式说「重新分析 / JD 变了 / 这份 JD 换了」→ 才重跑 P1（并覆盖 `01` 报告）
3. P2 内已存在文件 → **增量重生成该文件**，不删其他 Pack 产物（保留用户可能已改的内容）
4. **P1 后不生成材料 ≠ 失败**：此时产物只有 `01` 报告 + 知识回写，目录**不登记**投递索引（「分析过」≠「要投」，见 Step 10.D）

### 四个「停」不是同一件事

| 机制 | 性质 | 层次 |
|---|---|---|
| Step 6 Targeted Discovery | **补输入**（向用户追问证据，3-10 题） | P1 内部 |
| **Phase Gate** | **做决策**（要不要生成材料） | P1 / P2 之间 |
| Step 9.5 Delivery Finalization | **定稿导出**（opt-in：「我要投了」） | P2 内部 |
| **Portfolio Gate**（Step 9.6） | **确认要不要落盘成 PDF**（opt-in：「出作品集 / 要案例合册」） | P2 内部 |

> 用户若在 P1 说「别问了，直接出报告」→ 跳过 Step 6，未答问题转为 Gate 第 ③ 段的条件提示。

---

> **Step 8.x 编号说明（v2.18.0）**：本段步骤编号为 `8.5 / 8.6 / 8.8 / 8.9 / 8.10 / 8.12` —— **`8.7` 与 `8.11` 无对应步骤**（CHANGELOG 无删除记录，属历史跳号；**不补编号**，避免与历史留痕不符）。
> ⚠️ 与 `pack_templates/01_jd_match_report_template.md` 的 **Part 8.x**（报告章节编号，`8.0`–`8.7` 连续）**是两套独立体系，勿混**。

## Step 8.5: Evidence Routing Engine（证据路由引擎 v1.6.2）

### 目标

在生成 Greeting 前先对可用证据做路由分层。解决"跨域证据被选为岗位钩子"的问题。

### 路由规则

| 优先级 | 规则 | 操作 |
|:--:|------|------|
| **Rule 1** | Distance Priority | 对 Part 4 中 Strength≥4 的证据按 D0>D1>D2>D3 排序 |
| **Rule 2** | Role Relevance | 从 Part 2.1 Core Responsibilities 和 2.4 Ideal Candidate 提取关键词，与证据名做语义匹配。直接相关→升一级，仅间接相关→降一级 |
| **Rule 3** | Novelty Injection | 若 Primary+Secondary 均来自同一能力域，从 D2/D3 中选 Strength 最高作为 Curiosity（仅第三位） |

### 输出

写入 `01_jd_match_report.md` Part 9.1 Evidence Routing。

---

## Step 8.6: Platform Strategy（平台策略 v1.6.2）

### 目标

不同平台目标不同，不只是长度不同。

### 平台逻辑

| 平台 | 核心目标 | 禁止事项 |
|------|------|------|
| **Boss 直聘** | 让 HR 回复（非介绍自己） | 不用长段经历 / 不附简历 |
| **猎聘** | 建立专业感 | 不"一句话勾引" |
| **邮件** | 正式投递 | 不"反问一句"结尾 |
| **LinkedIn** | 建立关系（非求职硬推） | 不提求职 / 不附简历 / 不评估匹配度 |

### Boss 直聘专属规则

- 60-120 字，结构：1 句价值证明 + 1 个落点（问句 / 陈述 / 邀约，判据见 §Step X 落点判据）
- 证据策略：Part 9.1 Primary 证据 1 个
- 不以"期待您的回复"结尾 → 结尾须有**具体落点**，且**与上文证据同主题**；150 字上限内只留一个落点

### LinkedIn 专属规则

- 英文为主，80-120 字
- 结构：自我介绍 → 关注点 → 连接邀请
- 证据策略：Curiosity 或 Primary 中最行业相关的
- 不附简历

### 输出

写入 `01_jd_match_report.md` Part 9.2。

---

## Step 8.8: Greeting Strategy Selection（打招呼策略选择 v1.6.3）

### 目标

在 Evidence Routing 和 Platform Strategy 完成之后，输出推荐 Type + 备选 Type + 结构化推荐理由。不再输出全部 Type 版本。

### 推荐方案选择规则

| 条件 | Recommended Type |
|------|:--:|
| Decision ≥ 80 + HR Low + Primary Distance ≤ D1 | Type A |
| Decision 60-79 + HR Low-Medium | Type B |
| Authenticity C/D 或 HR High | Type C |
| Primary 中 Curiosity 证据 Strength=5 且与 Role 有关联 | Type D |

### 备选方案选择规则

| 推荐 Type | 常用备选 Type | 切换逻辑 |
|:--:|:--:|------|
| Type A | Type D | 主推太泛时，备选走好奇心破局 |
| Type B | Type D | 证据够但不惊艳，备选制造意外 |
| Type C | Type B | 转行风险高，备选先证明价值 |
| Type D | Type B | 好奇心强但 HR 偏保守时兜底 |

### 推荐理由必须结构化

```yaml
Why Recommended:
 - Match Basis: [Decision Score + Authenticity]
 - Evidence Basis: [Primary 证据 + Distance]
 - Risk Basis: [HR 风险 + 是否可控]

Why Alternative:
 - Switch Condition: [何时切换]
 - Difference: [语气/证据/策略差异]
```

---

## Step 8.9: Greeting Humanization（打招呼语人味化 v1.6.3）

### 目标

去"模型腔"和"报告腔"，让消息更像真人。

### 人味化规则

| 规则 | 说明 |
|------|------|
| 句子更短 | Boss 60-120字，语句短于 25 个字 |
| 不用AI连接词 | 避免"同时""此外""基于""因此""从而" |
| 不用总结腔 | 不写成简历摘要或报告段落 |
| 结尾有落点 | 问句 / 陈述 / 邀约**三选一**，判据＝**对方有话可回**（详见 §Step X 落点判据）；禁空表态 / 表决心 / 客套 |
| 不堆材料 | 1 主证据 + 至多 1 辅证据 |
| 不用过度自夸 | 推荐词："比较接近""有相关经验""之前做过""想了解下"；避免词："主导""大量""高度匹配""系统评估" |
| 开头不模板 | 不说"我有X年经验，在X做过X" |

### 输出

写入 `07/08_boss_greeting.md`（编号随 Pack：A=07 / B=08）Recommended Greeting + Alternative Greeting。

---

## Step 8.10: Recommended / Alternative Output（推荐/备选输出 v1.6.3）

### 输出规则

- 每平台仅输出 2 个版本（Recommended + Alternative）
- 每个版本附 Why Recommended / Why Alternative
- 附 Tone Notes + Do Not Say
- 不输出全部 Type 版本 / 内部评分术语

### 输出

写入 `07/08_boss_greeting.md`（编号随 Pack：A=07 / B=08）完整文件。

---

## Step 8.12: Narrative Alignment（叙事对齐 v2.6.1）

### 目标

在生成面试和回答材料之前，将 `07_career_identity` Career Narrative + `04b` Capability Priority 对齐到 JD 语境。

### 输入

| 来源 | 内容 |
|------|------|
| Step 4.5b Resume Identity Lock | 职业身份 + 禁止表达 |
| `07_career_identity` Layer 3 | Career Narrative（核心叙事） |
| `07_career_identity` Layer 4 | Capability Priority（Tier A/B/C） |
| Step 2 Hiring Intent + Step 3 Talent Persona | JD 需要什么样的人 |

### 输出

```yaml
Narrative Alignment:
 核心叙事: [07 Layer 3]
 JD 适配角度: [JD 需要什么角度]
 叙事主线: [07 核心叙事 + JD 适配 — 一句话]
 Tier A Stories: [按 Narrative Strength 排序的 Story Bank 条目]
 面试身份框架: [07 Professional Identity 的一句话变体 — 适配 JD 语境]

Narrative Strength（叙事强度 v2.7.1）:
 评估维度:
 - Problem-Solution Arc: 是否有清晰的问题→解决→结果线（0-5）
 - Memorability: 是否能让面试官记住（0-5）
 - STAR Completeness: Situation/Task/Action/Result 完整度（0-5）
 - Identity Alignment: 是否强化 07 Career Narrative（0-5）
 总分: [0-20]
 用途: 面试故事排序（Interview Pack + Answer Cards）
```

### 规则

- Narrative Mapping → 写入 `01_jd_match_report.md` Part 8.3
- Tier A Stories → 按 Narrative Strength 总分排序（非 TC 优先级），应用于 `04_interview_pack.md`
- **主故事阈值**：主故事优先取 **Narrative Strength ≥ 14** 的故事（总分 0-20，见上「叙事强度」）。
- 面试身份框架 → 应用于 `05_answer_cards.md` 的回答框架
- **通用叙事底料 → 先读 `13_interview_narrative_strategy.md` 全部 12 个 Part**，再做 JD 适配。**禁止绕过 13 从 07/05 重新拼装通用话术**——13 是底料，`04`/`05` 是切片。逐 Part 映射：
 - Part 1-5 → `04` §1-§5 与 `05` 的通用框架
 - **Part 6（口径纵深卡）→ `04` §5 风险题 + `05` 风险卡**：数字与规模口径**必须逐字对齐 13 Part 6.3 交叉校验表**，禁止在本轮临时加码
 - **Part 7（分轮次与分题型打法）→ `04` §7.1**：只填本轮实际情况（几轮 / 谁面 / 形式），通用打法不在 `04` 重复；7.4 分题型的「考什么形式」映射到 `04` §7 的「形式」列
 - **Part 8（面试后跟进）→ `04` §8**：只记本轮实际动作与回应，通用方法不在 `04` 重复
 - **Part 9（复盘回路）→ 落 `application-tracker/archives/{Company}_{Role}.md`**，不进 `04`
 - **Part 10（反向尽调）→ `04` §7.2「本轮定制反问」** + 公司业务/阶段判断：**结论**落 `01` **Part 2.2**、**论证**落 `01` **附录 B**；通用调研方法不在 `04` 重复（附录 B 生成规则见 Step 2.9）
 - **Part 11（录用阶段 / Offer 谈判与背调）→ 落 `application-tracker/archives/{Company}_{Role}.md`**，**不进 `04`**（`04` 只记本轮实际谈判过程与结果）
 - **Part 12（英文面试准备）→ `04` §10**（条件必填：JD 明确要求英语工作语言时）；卡壳处置话术与语言能力表述不在 `04` 重复
- Step 9 简历生成前必须先完成本步骤

---

## Step 9: Capability-Driven Resume Generation（能力驱动简历生成 v2.6.4）

> **Phase：P2** —— 本节及 9.0 / 9.1 属材料生成层，须在 Gate 放行后执行；续跑时**从 `01` 报告取输入，不重跑 Step 1-7**。

### 生成顺序（不可逆）

```
Step 4.5b: Resume Identity Lock
 ↓ 确定职业身份（核心名词来自 07，不可变）
Step 3.5: Skill Weight（JD 关键词提取）
 ↓ 确定 JD 需要什么能力 + ATS 关键词
04b → Capability Interpretation（v2.6.4 第一层）
 ↓ 每条经历：原始岗位 → 角色解释 + 形成 TC + 关键证据
04b + Evidence Distance D0-D4 → JD Mapping（v2.6.4 第二层）
 ↓ JD 要求 ← TC ← 证据 ← D0-D4 距离 → 匹配写法方向
03_projects
 ↓ 按 04b TC 关联度筛选证据
02_timeline
 ↓ 补充时间线和公司信息（辅助输入，不驱动身份）
ATS Evidence Output（v2.6.4 第三层）
 ↓ 基于前两层中间产物 + E01-E04 检查 → 生成简历
→ 生成简历
```

### Capability Mapping（v2.6 新增）

JD 中的每项关键要求，必须映射到 04b 的 TC：

| JD 要求 | 映射方式 | 结果 |
|------|------|------|
| [JD要求A] | → 找 04b 中匹配的 TC 编号 | TC001 → 在 03 中搜索 TC001 关联的案例作为证据 |
| [JD要求B] | → 找 04b 中匹配的 TC 编号 | TC002 → 03 中 TC002 关联的案例覆盖多个原始岗位 |

**不是**按 JD 关键词去 Timeline 中搜索岗位名匹配的经历，而是按 TC 编号去 03 的 TC 映射字段找证据。

**核心能力行的工具附注（v2.37.0 修订）**：工具的**唯一展开位**仍是「技能与认证 · 技能」行 —— 附注**只作索引**（写 `能力名（工具）`，禁写熟练度 / 用途 / 第二个工具）。

| 项 | 规则 |
|---|---|
| **数量** | 全节 **≤ 2 处**；每处**括号内只放 1 个工具名**（含 `/`、`、`、`,` 即不合格 —— **并列多工具正是 v2.27.0 实测「核心能力节膨胀到 4 行」的原因**） |
| **资格（二选一，优先级由高到低）** | ① **JD 明示物**：工具名出现在 **`01` 的 Part 1（JD 原文）**；或 ② **该能力的首选证据工具**：`04_skill_graph` 中该能力**首要证据**（等级 ≥ Familiar + 有具体项目载体） |
| **硬否决** | `04_skill_graph` **查不到独立条目**的工具 **一律禁附** —— 无论 JD 多么强调（无证据 = 不实陈述） |
| **绑定** | 附注必须挂在**与该工具直接对应**的能力上（`<能力A>（<工具A>）` ✅ ／ `<能力B>（<工具A>）` ❌） |
| **强制判定** | 每个能力词都须**显式给出**「附 / 不附」结论并**留痕**（`<!-- tool-slot: … -->`）。**「默认 0 处」是输出结果，不是免于判定的理由** —— 曾有投递包误读为「默认值 ⇒ 直接留空」，该附的 1 处没附 |
| **留痕格式** | `<!-- tool-slot: [附] <能力名>(<工具>) — 依据=<JD 明示 Part1 要求N \| 04 首选证据>；[不附] 其余 N 项 — 原因=<无匹配工具 \| 工具无 04 条目> -->`（净化步骤删除该注释，与其它 `<!-- -->` 同步） |

⚠️ **JD 原文边界**：判断「JD 是否明示某工具」时，**只允许引 `01` 的 Part 1 原文**。报告其余部分（Capability Mapping / Top 亮点 / 打招呼语 / Interview Pack）出现的工具名**多为我方描述**，**不得**作为「JD 明示」依据。反例：某工具名在历史报告中多次出现，**全部在 Part 1 之外**（JD 正文未提），却被当成「JD 明示」⇒ 写出「交集 ≥2」的错误理由注、并据此漏附该工具。

### Step 9.0: Per-Experience Engine Loop（逐经历重构循环 v2.7.1）

对 Timeline 中的每条经历，不直接写入简历，而是依次执行以下循环。Reframing 在此循环中作为生成引擎而非事后检查。

```
对于每条经历：
 1. Capability Interpretation
 → 输出该经历的 角色解释 + 形成 TC + 关键证据
 2. JD Mapping
 → 输出 JD 要求 ← TC ← D距离 → 写法方向
 3. 基于 JD Mapping 的「写法方向」生成该段简历文本
 → Direct(D0-D1)：肯定语气
 → Adjacent(D2-D3)：可迁移语气
 → D4：跳过，不写入简历
 4. E01-E04 单段检查 → 通过则追加到简历 → 不通过则重写该段
```

只有全部经历生成完毕且通过 E01-E04 后，进入 Step 9.1 Resume QA Layer。

### Capability Interpretation（角色解释层 v2.6.4）

**每段工作经历在放入 ATS 简历前，必须生成一个中间结构化产物：**

```yaml
Capability Interpretation:
 原始岗位: [合同岗位名称]
 公司: [公司名]
 时间段: [YYYY.MM - YYYY.MM]
 角色解释: [该岗位在能力体系中承担的角色 — 来自 R03 Role Interpretation]
 形成能力:
 - TC001: [该 TC 在此经历中的具体体现]
 - TC002: [体现]
 关键证据: [03 中该经历的量化结果摘录]
```

**规则**：
- 角色解释**必须是角色标签**（取自 04b 该 TC 在**本赛道** `Position Constraint.推荐` 的既有措辞），**不得写成职责描述**（「负责 / 参与…」式句子）
- 形成能力必须能在 03 中找到对应 Evidence
- 此层作为 JD Mapping 的输入，不直接进入简历

### JD Mapping（JD 匹配映射层 v2.6.4）

**对每个 Capability Interpretation，映射到 JD 要求 + Evidence Distance：**

```yaml
JD Mapping:
 JD 要求: [JD 中的具体能力要求]
 对应 TC: [TC001 / TC002]
 证据距离: [D0 / D1 / D2 / D3 — 来自 Step 5.5 Evidence Distance Analysis]
 匹配写法方向:
 Direct(D0-D1): "已验证"
 Adjacent(D2-D3): "可迁移"
 Missing(D4): 不写入简历
 JD 措辞映射: [JD 原文关键词列表 — 用于 ATS 关键词密度]
```

**规则**：
- 每条 JD 要求至少映射一个 Capability Interpretation
- D0-D1 直接用肯定语气（"主导/负责"）；D2 从可迁移角度写（"在 [原始场景] 中承担的 [角色] 职责，形成了可迁移至 [JD场景] 的 [能力]"）；D3 简化为辅助证据；D4 不出现在简历中
- 此层输出作为 ATS Evidence Output 的生成指令

### ATS Evidence Output（ATS 证据输出层 v2.6.4）

基于 Capability Interpretation + JD Mapping 中间产物 + E01-E04 检查，生成 ATS 简历文本。

**生成顺序**：
1. 取 Capability Interpretation 的「角色解释」→ 作为工作内容的叙事视角
2. 取 JD Mapping 的「匹配写法方向」→ 决定语气（已验证/可迁移）
3. 取 JD Mapping 的「JD 措辞映射」→ 融入关键词密度
4. E01-E04 检查 → 通过后输出
5. **跨节去重（v2.23.5）**：同一量化指标 / 同一角度**全简历只出现一次** —— 工作经历保留「职责与产出」、项目经历保留「范围与决策」；生成后逐项比对两节，重复项从**项目经历**侧改写，**且优先从「项目成果」条处置**（该条为重复震中 —— 三档实验实测旧形态 11 / 13 处真重复出自此条）；**「项目背景」须为「项目 / 环境」主语（不含「我」）且不复述标题行、不载工作经历已出现的数字**（QA-6 检查点）

### ATS Keyword Preservation（v2.6）

Capability Mapping 与 ATS Keyword Extraction 是并行层，不替代：

- **Step 3.5 Skill Weight** → 提取 JD 原始措辞 → 融入简历关键词密度（如 "[某关键词A]"、"[某关键词B]"、"[某关键词C]"）
- **Step 4.5a → 04b TC 映射** → 决定证据选取 + 经历叙事方向（如 "TC001 对应案例3"）
- 两者在简历中同时生效：TC 控制「选什么经历、怎么写」，JD 关键词控制「用什么词写」

### ATS Reframing（v2.6.2 新增）

**ATS Resume 的 Experience Reframing 与 Online Profile 是两种不同机制。**

| 维度 | Profile Reframing | ATS Reframing |
|------|------|------|
| 目标 | 建立职业身份（Identity Construction） | 证明岗位匹配（Evidence Optimization） |
| 输出 | 职业形象（Identity） | JD 证据（Evidence） |
| 核心问题 | 我是谁 | 为什么录用我 |
| 推理链 | Experience→Capability→Identity | Experience→Capability→JD |
| 可抽象程度 | 高 | 中 |
| 是否允许职业包装 | 可以（如 "跨组织协调推动者"） | 很少（必须有可追溯证据） |
| 是否允许职责升级 | 不允许 | 不允许 |
| 验证标准 | 市场定位是否成立 | 面试追问是否能回到原始事实 |

**ATS Reframing Pipeline**：

```
Experience（原始事实）
 ↓
Capability（能力抽象 — 来自 04b TC）
 ↓
JD Mapping（JD 要求 → 对应 TC → 对应证据）
 ↓
Evidence（JD 语言 + 可追溯事实）
```

注意：ATS 推理链不到 Identity 层。不生成「职业形象」，只生成「能力证据」。

（补充：`Step 4.5b` 仍会把 `07` Layer 2 Career Positioning 作为 **headline 的约束层** —— 它约束「不许写成什么」（否定集），而 headline 的正面措辞仍由能力证据产出。故本句与 Step 4.5b 不矛盾：**Identity 是约束，不是叙事驱动源**。）

#### Evidence Preservation Rules（E01-E04 v2.6.2）

##### Rule E01 — Traceability（可追溯性）

每一条 ATS 描述必须可追溯回 `02_timeline`、`03_projects`、`04_skill_graph`、`04b` 中的原始证据。

- 通过：面试追问「请具体讲讲」→ 可回到真实经历
- 不通过：追问后只能继续编 → FAIL

##### Rule E02 — Perspective Not Authority（视角可改，级别不可改）

Reframing 允许改变视角，不允许改变责任等级。

- 允许：[原始岗位 A] → [能力视角角色名]（实际干过）
- 不允许：[原始岗位 A] → [更高级别头衔]（级别变了）

##### Rule E03 — Capability Not Authority Upgrade（能力可升级，权限不可升级）

Reframing 允许能力抽象，不允许权限升级。

- 允许：[某操作] → [某管理能力]（能力抽象）
- 不允许：[参与讨论] → [决策负责人]（权限升级）

##### Rule E04 — Interviewer Traceability（面试追溯性）

所有 Reframing 后的描述必须能回答面试官追问：「请具体讲讲当时是怎么做的」。

- 追问能回到真实经历 → PASS
- 追问只能继续编 → FAIL

##### Rule E05 — Reframing Arbitration（层级仲裁顺序 v2.13.0）

当同一段经历在多个层级同时产出候选表达时，按**固定优先级**取用；高优先级层已给出表达时，低优先级层**不得覆盖**。

| 优先级 | 层 | 表达性质 | 举例 |
|:--:|---|---|---|
| 1（最高） | **事实层** | 岗位名 / 公司 / 时间段 | 原样保留，不可改写 |
| 2 | **角色解释层** | 角色级标签（白名单来源见 `R03`） | 该岗位在能力体系中的角色标签 |
| 3 | **职责动词层** | 职责动词升级 | 参与 → 建立 / 负责 → 主导 |
| 4（最低） | **能力抽象层** | 能力维度概括 | 交付节奏控制 / 组织协同 |

- **事实层永不参与竞争** —— 它不与其他层争，只作为**不可改写的边界**存在。
- **角色解释层可用时优先于职责动词层**；两层**不冲突**（可同现于一句：角色标签作主语 + 升级后的动词作谓语）。
- 低优先级层**不得反向覆盖**高优先级层；冲突时以高优先级为准。
- 各层均受 `E01`/`E04` 约束：任一层的表达都必须可追溯回原始证据。
- 若角色解释层**无合法来源**（见 `R03` 的 fail-safe）→ 该层**空缺**，由职责动词层承接，**不得**用能力抽象层冒充角色标签。

### Resume Identity Lock（v2.6）

```
简历身份锁定规则：
- 简历第一段「职业定位」= Step 4.5b 的职业身份核心名词（来自 07）
- 「求职意向」行 = JD 岗位名（不填 07 Positioning）
- Timeline 中的原始岗位名称仅作为「公司·岗位」行的事实信息
- 工作内容描述以 Capability Identity 关键词为主语
- 任何从 Timeline 自动推断「我是XX岗位」的行为 → 阻断
- 07 Layer 5 中列出的原始岗位不得出现在简历的身份表达层（**∖ Layer 2 已收录方向**）
- 「职业定位」段**不含**城市 / 目标方向 —— 二者由头部字段承载（`> 求职意向：…｜城市` / `基本信息 · 所在城市`）；定位段只写身份核心名词 + 年限行业 + 最强能力（v2.23.5）
- 「职业定位」段长度建议 **≤ 4 行**（PDF 渲染口径 · **建议值、不阻塞**）；禁复述工作经历量化（v2.23.5）
```

### Step 9.1: Resume QA Layer（简历自检层 v2.7.1）

简历生成后、输出前，执行四项检查。任一不通过 → 重写对应段落。

#### QA-1: Identity Drift Check（身份漂移检查）

检查简历中是否存在与 Step 4.5b Identity Resolution 冲突的表达。
- Headline/第一段中是否出现 07 Layer 5 禁止表达（**已剔除 Layer 2 收录方向**）→ 是则替换
- 工作经历中是否从 Timeline 自动推断身份 → 是则重写

#### QA-2: Capability Gap Check（能力缺失检查）

检查 JD 要求的 Top 3 关键能力是否在简历中有对应证据。
- 缺失 → 标记 `[缺证据]`，不编造

#### QA-3: D3 Over-Packaging Check（D3 过度包装检查）

检查 D3 级别的 Adjacent Match 在简历中的表达是否超过「可迁移」语气。
- 出现「主导/负责」等 Direct 语气 → 降级为「参与/协助」

#### QA-4: Identity Regression Check（身份回退检查）

检查简历尾部是否退化成原始岗位叙事。
- 最后一段工作经历如回到「负责 [某操作]」流水账 → 重写为能力视角

#### QA-5: Capability Tool Slot Check（核心能力工具位检查 v2.37.0）

五项**同时**成立才算合规：
- ① **数量**：「核心能力」**全节**工具附注 **≤ 2 处**；每处括号内**仅 1 个工具**（含 `/`、`、`、`,` 分隔即不合格）
- ② **资格**：每个附注**二选一**成立 —— **(a) JD 明示**：工具名出现在 `01` 的 **Part 1 JD 原文**（⚠️ **不得以报告其他段落为依据**）；**(b) 首选证据**：该工具是 `04_skill_graph` 中该能力的**首要证据**（等级 ≥ Familiar + 有项目载体）
- ③ **证据存在**：工具名**必须**在 `04_skill_graph` 有**独立条目**；查不到 ⇒ **禁附**（无证据工具）
- ④ **不重复展开**：附注只作索引；熟练度与用途**只**写在「技能与认证 · 技能」行
- ⑤ **判定留痕**：`02` 头部须有 `<!-- tool-slot: … -->`，写明**每个**能力词的「附 / 不附」与依据；**缺该行 ⇒ 视为未判定**（「默认 0 处」≠「免判定」）

#### QA-6: Cross-Section Duplication Check（跨节复读检查 v2.23.5）

检查「项目经历」是否与「工作经历」重复出现**同一量化指标**或**同一角度**。
- **项目背景三槽检查（v2.23.5 形态细化 2）**：㈠ 处境 / ㈡ 约束 / ㈢ 代价 **三槽齐备**（可缺项，但须**有意为之**）；主语 = **项目 / 环境**、**禁出现「我」**；**禁复述 `###` 标题行**；**禁出现工作经历已载的量化数字**
- 重复 → **一律从「项目成果」侧处置**：删除该量化 → 或移入「核心贡献」换角度表述 → 或降为定性影响；仍无可写内容则**省略该标签**（禁为填而填）
- 判据 = 「同一信息只在一个位置出现」；项目经历的形式为「**项目背景**（三槽：处境 / 约束 / 代价 —— 主语 = 项目 / 环境、**不含「我」**）+ **核心贡献**（**单条**，内部可载多个角度 clause）+ **项目成果**（可选）」
- **「项目成果」取数闸门**：只收 ① 工作经历**未出现**的**项目独有**量化 ② 定性闭环 / 影响；两者皆无 ⇒ **省略该标签**（依据：三档对照实验实测旧三标签形态 13 处跨节命中中 **11 处真重复出自此条**）

### Pack 策略（v2.6 更新）

按 Step 7 的策略决定生成哪套文件。详细产出合约见 `references/output_contracts.md`；**各产物文件的章节骨架模板见 `references/pack_templates/`（01-08 实体模板，含编号映射规则，见其中 README）**。生成时按 Pack 实际编号落盘——Boss Greeting 在 Pack A = `07`，Pack B = `08`，禁止写死 07。

**v2.12.0**：简历生成前，先读取对应 Track 文件的 `## Track Strategy` 段（`career-dna/10_career_tracks/{track}.md`），使用其中 **S1 Recommended Positioning / S2 Self-Intro Script / S3 Project Priority / S4 Story Mapping** 作为生成指令。（v2.12.0 起废除独立的 `{track}_strategy.md` 写法。）

**所有 Pack 中的简历生成，必须先执行 Step 4.5b Resume Identity Lock。简历中的「职业定位」段统一来自 07，不由 JD 或 Timeline 自动推导。**

### Pack A: Strong Fit — 投递包（Match ≥ 80）

| # | 文件 | 用途 |
|---|------|------|
| 1 | `01_jd_match_report.md` | 完整 JD 分析 + Capability Translation |
| 2 | `02_resume_cn.md` | 中文 ATS 简历 |
| 3 | `03_resume_en.md` | 英文 ATS 简历 |
| 4 | `04_interview_pack.md` | 面试准备包 |
| 5 | `05_answer_cards.md` | 回答卡片库 |
| 6 | `06_upgrade_plan.md` | 竞争力升级计划 |

> **Pack A 附加产物**：`07_boss_greeting.md`（Boss 打招呼语，Step X 生成；版式见 `pack_templates/08_boss_greeting_template.md`，编号映射见其 README）。

### Pack B: Moderate Fit — 投递+补强包（Match 60-79）

| # | 文件 | 用途 |
|---|------|------|
| 1 | `01_jd_match_report.md` | 完整 JD 分析 |
| 2 | `02_resume_cn.md` | 中文 ATS 简历 |
| 3 | `03_resume_en.md` | 英文 ATS 简历 |
| 4 | `04_interview_pack.md` | 面试准备包 |
| 5 | `05_answer_cards.md` | 回答卡片库 |
| 6 | `06_gap_analysis.md` | **能力差距分析（v1.5.1 新增）** |
| 7 | `07_upgrade_plan.md` | 升级计划 |

> **Pack B 附加产物**：`08_boss_greeting.md`（Boss 打招呼语，Step X 生成；B 多一个 06_gap_analysis → greeting 顺位 08）。

### Pack C: Stretch Fit — 转岗包（Match 40-59）

| # | 文件 | 用途 |
|---|------|------|
| 1 | `01_jd_match_report.md` | 完整 JD 分析 |
| 2 | `02_transition_resume_cn.md` | **转岗中文简历** — 突出 Adjacent Match 可迁移能力 |
| 3 | `03_transition_resume_en.md` | **转岗英文简历** |
| 4 | `04_transition_feasibility.md` | 转岗可行性评估（含 Capability Translation 能力迁移分析） |
| 5 | `05_gap_analysis.md` | 能力差距分析 |
| 6 | `06_learning_roadmap.md` | 学习路线图 |
| 7 | `07_interview_pack.md` | 面试准备包（+ 转岗高频问题） |

> **落盘命名规则（v2.18.0 定论）**：产物**一律数字前缀**，编号 = **本 Pack 清单顺位**；`XX_*` **只是模板文件名**（模板跨 Pack 复用，故它自身编号不固定）。Pack D 同此规则。
> 依据：Pack A/B 存量实例一律数字前缀（`02_resume_cn` / `06_gap_analysis` / `08_boss_greeting`…），且 `XX_*` 与数字混用会在 Pack C/D 产生两套候选名。

### Pack D: Weak Fit — 学习路线包（Match < 40）

| # | 文件 | 用途 |
|---|------|------|
| 1 | `01_jd_match_report.md` | JD 分析 |
| 2 | `02_gap_analysis.md` | 能力差距分析 |
| 3 | `03_transition_feasibility.md` | 转岗可行性评估 |
| 4 | `04_learning_roadmap.md` | 学习路线图 |

> Pack D 不生成简历和面试包，避免硬包装。

> **A/B 通用附加产物**：`09_portfolio_book.md`（作品集合册**草稿** · **Step 9.6 Phase A**）—— **固定编号 09**（**不随 Pack 顺位变化**；与 boss_greeting 的「A=07 / B=08」顺位规则**不同**）。A/B 均适用，C/D 可选（见 §Step 9.6）。**落盘名声明真源 = `assets/templates/resume-outputs/09_portfolio_book.md` 头部。**

### Portfolio Selection（作品集推荐 v2.1）

在生成 Interview Pack 之前，从 `12_portfolio_candidates.md` 中推荐与本 JD 最匹配的 Ready 项目。

#### 匹配规则

1. 取 Ready 项目（Readiness ≥ 70%）
2. 与 Part 4 Evidence Matrix 的能力条目做交集比对
3. 取与 Primary Evidence 同项目且 Readiness 最高的前 3 个
4. **（v2.23.0）案例库本赛道口径变体** —— 读 `portfolio-outputs/` 索引，取 `Variant` 与本 JD Track 匹配的变体材料（**同 `Project` 的多个变体只算 1 个案例**）

#### 输出

写入 `01_jd_match_report.md` Part 8 新增 Portfolio Selection 表。

| 优先级 | 推荐项目 | Readiness | 匹配理由 | 展示方式 |
|:--:|------|:--:|------|------|
| Top 1 | [项目A] | 91% | 与 JD 核心能力直接对应 | 面试开场深度案例 |
| Top 2 | [项目B] | 86% | 补强 JD 次要能力 | 聊到相关话题时引出 |
| Backup | [项目C] | 71% | 展示交叉能力 | 面试尾声补充 |

**「补充候选」节（v2.23.0 · 拍板 ⑤ ㊁）**：案例库**本赛道口径变体**输出到**单开的「补充候选」节**（**不并入上表**）—— 变体语义 ≠ 项目候选，**混表会污染计数**。该节 = **Step 9.6 Phase A 的直接输入**（表列：`案例 / Project / Variant / Disclosure / 适用环节`）。

---

## Step 9.4b: Presentation Theme Choice（呈现层配色选择 · v2.40.2 · **可选**）

### 目标

**只决定「长什么样」，不决定「写什么」** —— 内容 / 证据 / 评分在 Step 9 已定；此处只选配色。**改色 = 重渲，不动正文**。

### 何时做

**Step 9.5（投递定稿）之前**。品牌色来源 = **附录 B（Tier 2）记录的「视觉标识主色」**。
- **默认路径**（用户**未**表达品牌色偏好）：**不额外去查** —— 未做 Tier 2 / 附录 B 主色为「未获取」⇒ 品牌色选项不出现，只给默认 + 行业色（**Tier 1 恒如此**）
- **例外路径**（用户**显式**指定 ② 公司品牌色）：见下方补查通道，**只在 Tier 2 包内适用**

**补查通道（v2.41.0 追加 · 反向触发钩子）**：**仅当三条同时成立** —— ① **本包已做 Tier 2**；② 用户在 9.4b **明确选了 ② 公司品牌色**；③ 附录 B 主色标为 `未获取（未外查 · …）` —— 才允许 **一次有边界的补查**：
- **范围**：只访问**公司官网首页**，只取主色 hex（`#RRGGBB`）；**不取 logo / 不用企业字体 / 不外扩到其他信源 / 不补写公司信息**
- **结果**：取到 ⇒ 仅作本次 `--theme-hex` 输入，留痕进 `_render_meta.json` 的 `theme.source = "step9.4b 补查"`；取不到或官网不可达 ⇒ 明确告知「品牌色不可用，已回退默认蓝白」，**不猜、不估**
- **红线**：补查结果 **不回写 `01` 报告的附录 B / Part 2.2 / Part 7，不改任何评分或结论** —— P2 呈现层动作不得反向污染 P1 事实层（**合成结果回写真源 = 回写事故**）
- **不是默认动作**：用户未选品牌色 ⇒ 一次都不查；已标 `已外查 · 官网未取到色值` ⇒ **不重复访问**；**Tier 1 / 未做 Tier 2 ⇒ 通道整体不适用**（品牌色选项本就不出现，用户无从选择）

### 三选一（默认项恒为「默认蓝白」）

| 选项 | 来源 | 做法 |
|---|---|---|
| ① **默认蓝白**（默认项） | 模板原值 | **不传任何主题参数** ⇒ 观感**零回归**（与历史包完全一致） |
| ② **公司品牌色** | 附录 B 的主色 hex | `--theme-hex "#XXXXXX"` ⇒ 派生 11 变量 + 可读性门禁 |
| ③ **行业氛围色** | 赛道 `theme:` 字段（**每赛道 2 个候选**） | `--theme-preset <名>` ⇒ 派生 11 变量 + 门禁 |

> **② 的出现条件**：仅 **Tier 2 包**且主色可得（附录 B 已取到 hex，或补查成功）时才列为选项；**Tier 1 / 主色标「未获取」且用户未选品牌色 ⇒ 只给 ① + ③**。

### 派生与门禁（**唯一实现源** = `export_resume.py`）

- **派生**：1 个主色 → 11 个调色板变量（色相锁定 / 饱和度钳制 / 明度按对比度反解 / `--accent-rgb` 同步）—— 公式与阈值见 `assets/templates/_shared/palette.css` 注释块
- **门禁 5 项**：正文 on 白底 ≥7 ｜ 强调色 on 白底 ≥4.5 ｜ 白字 on 顶层梯形 ≥7 ｜ 白字 on 底层梯形 ≥4.5 ｜ 灰度可辨 ≥3
  ⇒ **不达标即钳制并明确告知**（「品牌色 `#XXXXXX` → 已调整为 `#YYYYYY`，原因：…」），**不静默改**
- **留痕**：选定结果落 `_render_meta.json` 的 `theme` 字段（来源 / 主色 / 11 变量 / 门禁明细 / 调整说明）⇒ 事后可追溯

### 纪律

- **三个配色入口互斥**（`--theme` / `--theme-hex` / `--theme-preset`）⇒ 同时给则**渲染器报错退出**，不静默取其一
- **只用色，不用 logo / 企业字体**（商标红线）
- **仅作用在 PDF / HTML / DOCX 产物**；Boss 在线简历页面**无颜色** ⇒ 本 Step 对其零影响
- **默认不动**：不选 = 默认蓝白 ⇒ **零回归**（默认路径不派生、不覆盖任何变量）

### 何时**不**做

| 情形 | 处置 |
|---|---|
| 同一批多份 JD 打包投递 | 保持默认（配色不一致会露怯） |
| 渠道只收在线简历（无颜色载体） | 跳过（零成本） |
| 附录 B 未取到主色，**且用户未选品牌色** | 品牌色选项**不出现**，只给默认 + 行业色（**默认路径，零成本**） |
| 附录 B 主色标为 `已外查 · 官网未取到色值` | 不重复访问；品牌色选项不出现并说明原因 |
| **Tier 1 / 未做 Tier 2** | 品牌色选项不出现，**补查通道不适用**（只给默认 + 行业色） |

> **唯一例外**：用户明确选 ② 公司品牌色 且成因 = `未外查` ⇒ 走上方**补查通道**（一次、只取色、不回写 P1）。

---

## Step 9.5: Delivery Finalization（投递定稿 v2.8）

### 目标

将 Step 9 生成的 working 版简历（含推理标注）转化为**可直接投递的定稿包**：净化 → 审核 → 导出 Word/PDF。解决"md 简历含 `<!-- -->` 注释、TC/D 标注不能直接投递"的最后一公里问题。

**v2.8 范围**：仅中文版（`02_resume_cn.md`）。英文版（`03_resume_en.md`）待中文版验证后扩展——管道零改动，仅换输入文件 + 英文模板 + 字体栈。

### 触发（opt-in）

Step 9 简历生成后，用户说"转投递版 / 导出投递 / 我要投了"时进入。不自动执行。**PNG 载体（v2.24.0）是其 opt-in 子项** —— 用户另说"**要发图 / 截图发 Boss**"时才出。

> **边界（v2.23.0）**：**9.5 = 简历定稿 · 9.6 = 作品集合册定稿** —— 两者都是 **P2 内部 opt-in**、**互不依赖**，也都**不是 Phase Gate**（见 §四个「停」）。

### 产物结构（新增 deliverables/ 子目录）

```
resume-outputs/{date}-{company}-{role}/
├── 02_resume_cn.md # working 版（保留推理标注，供追踪迭代）
├── 09_portfolio_book.md # 合册草稿（Step 9.6 Phase A；= Portfolio Gate 交付物）
└── deliverables/
 ├── 02_resume_cn_final.md # 净化后 md（供用户审核）
 ├── 02_resume_cn_final.docx # 定稿 Word
 ├── 02_resume_cn_final.pdf # 定稿 PDF
 ├── png/ # PNG 载体（v2.24.0· opt-in）：02_resume_cn_final_p{i}.png / _long.png
 # （v2.24.0**无** cover_letter_final —— 求职信改由用户自拟，参见 07/08_boss_greeting.md「邮件版」）
 └── 09_portfolio_book_final.{md,html,pdf,docx} # 作品集合册（Step 9.6；源 = portfolio-outputs/ 案例库）
```

**working 与 final 物理隔离**：追踪用 working 版，投递用 deliverables/。**skill 只读 .md 文件，永不读取 .docx/.pdf 二进制**（格式转换不经过 LLM，token 成本 ≈ 0）。

### 流程（5 步）

| 步骤 | 操作 | 执行者 |
|------|------|--------|
| 1. 净化 | L1 剥离 `<!-- -->` 注释块；L2 剥离 D0-D3 标注行、TC 编号、版本号注释；收集 `[待补充]` 单独列出 | LLM |
| 2. 审核 | 用户按 Delivery Checklist 逐项核对 final.md | 用户 |
| 3. 修改 | 用户改 final.md；此后 final.md 为**定稿事实源**（单一事实源：小改直接改 final.md 再导出，大幅迭代回 working 版重走） | 用户 |
| 4. 导出 | 运行 `scripts/export_resume.py` 生成 docx + pdf | 脚本（无 LLM） |
| 5. 目检定稿 | 用户打开 docx/pdf 确认分页/字体/无乱码 | 用户 |

### 净化规则（Strip Rules）

| 层 | 规则 | 校验 |
|----|------|------|
| L1 结构剥离 | 删除所有 `<!-- -->` 注释块 | grep 无 `<!--` |
| L2 语义剥离 | 删 D0-D3 标注、TC 编号、版本注释；`[待补充]` → 提示用户先补或删除 | grep 无 `TC\d+`、无 `D[0-3]`、无 `[待补充]` |

**铁律：净化不改内容，只剥离标注**（不编造、不美化，与 Evidence Driven 一致）。PII 反转：工作版用 `[XX]` 脱敏，投递版由用户在审核时填入真实值。

**v2.40.2 例外 · L3 投递形态收敛（final-shape-contract）**：`working` 与 `final` 是**两层契约**，不可混用 ——

| 层 | 标题 | 元数据节 | 核心能力 |
|---|---|---|---|
| working `02_resume_cn.md` | `# [姓名] — 岗位A / 岗位B`（`pack_templates` 渲染契约 ①） | `## 基本信息` / `## 求职意向` **必备**（闸门按模板骨架校验产物 ⊇ 真源） | 允许推理层展开（Capability Interpretation 中间产物） |
| **final `deliverables/02_resume_cn_final.md`** | **`# [姓名]`（纯姓名，1 行）** | **两节删除**；字段归并进 `>` 引用块（意向 / 电话邮箱 / 城市年限 / 语言） | **1–3 行 · 4–6 个能力词**，`｜` 分隔，禁 bullet / 英文释义 / 量化证据；**工具名附注按 §Capability Mapping 乙案**（全节 ≤ 2 处 · 每处括号内仅 1 个工具 · 须 `04_skill_graph` 有独立条目 · 须留 `<!-- tool-slot -->` 判定痕）|

⚠️ **这是「净化不改内容」铁律的唯一例外**：L3 只做**归并与压缩**，禁改写事实、禁新增数字、禁把证据挪位。

**核心能力长度与工具附注（v2.40.2 口径修订）**：核心能力**允许 1–3 行**（渲染后视觉长度 ≤ 3 行），
并**允许保留少量工具名**（工具是「最醒目处的关键词位」）。但工具名只能走 §Capability Mapping 的**乙案**：
全节 **≤ 2 处**、每处括号内**仅 1 个工具**（并列多工具仍禁）、工具须在 `04_skill_graph` 有**独立条目**、
且须在 working 头部留 `<!-- tool-slot: … -->` 判定痕。**工具名附注 ≠ 能力名的英文释义**（`<能力名>（<缩写>）` 这类同义缩写仍禁）。
长度放宽**只放宽行数与工具位** —— 证据数字 / bullet / 展开式推理层仍一律禁（那三项才是历史上「核心能力膨胀到 8 行」的成因）。
**历史教训**：早期包曾临场执行 L3 但未成文 ⇒ working 的多节结构、标题定位短语、长核心能力被原样带进投递版，连续静默通过（探针只扫 `{JD}/*.md`，`deliverables/` 零校验）。机检 `final-shape-contract` 按同一判据守闸。

### 行级写法（v2.27.0 · 生成期规则 · 净化须原样保留）

`02_resume_cn.md` 起用四条**行级写法**（渲染端由 `export_resume.py` 注入 `<div class="hang|sub">` 与 `.entry-note` 承载）：

| # | 写法 | md 形态 | 渲染结果 |
|:--:|---|---|---|
| ① | **二级缩进行** | 行首 **2 个空格**、无 `- ` | 比同级再缩一级的缩进块 |
| ② | **悬挂块** | 某段落**紧接 ≥1 个二级行** | 该段落首行顶格、其余行**对齐到其标签之后**（缩进量 = 标签渲染宽度，由 `_emw` 折算 ⇒ **不要在 md 里手调空格**） |
| ③ | **裸行注记** | 条目内**不带 `- `** 的独立行 | **注记行**（`.entry-note`：无 bullet、缩进，仍与同级 bullet **同属本条目**） |
| ④ | **栏目强调** | `==栏目==` | 加粗 + 主题色（**每页 ≤3 处** ｜ 沿用 ``） |

⚠️ **净化（L1/L2）只剥标注、不碰行级形态** —— 行首缩进与「无 `- `」是**内容**，剥离即改变版式（参上「铁律」）。
⚠️ **③ 修订 ``（v2.24.0）**：旧规则把「含 meta 的节，正文归入条目 bullet 行」；v2.27.0 起**裸行 = 无 bullet 的注记行**（bullet 行**只**由 `- ` 产生）。⇒ 旧警示「裸行会被渲染到本节全部标题之前」**已失效**（渲染器已加 body → 当前条目 兜底）。

**目检（Step 9.5 第 5 步）加检**：① 同一 (条目, 标签) 下不得出现**两种形态混排**；② 悬挂块的缩进**跟着标签宽度走**（不得标签与首行错位）；③ `==栏目==` 计数 **≤3 / 页**。

### final.md 结构约定（v2.8.1 渲染依赖）

final.md 顶部必须有 header 区块（`>` 引用行，供姓名/意向/2×2 信息渲染）：

```markdown
# [姓名]

> 求职意向：[目标岗位] ｜ [期望城市]
> 电话：[电话] ｜ 邮箱：[邮箱]
> 城市：[城市] ｜ 年限：[工作年限]

## 职业定位
...
```

- 第 1 行 `# ` = 姓名；3 行 `> ` = 意向/信息（`｜` 分隔两栏，标签用 `：` 分隔）
- 其余 `## ` 节自动进入"节"列表；`### ` 行 = 条目 meta（蓝色加粗）；`- ` bullet 归入当前条目（有 meta 时）或当前节段落
- `**加粗**` 在 docx/pdf 渲染为加粗、HTML 渲染为 `<b>`
- **行内标记体系（v2.24.0+ · 「支持什么 / 不支持什么 / 不支持时的行为」三问已答）**：
 - **支持**：`**加粗**` → `<b>`；`==强调==` → **加粗 + 主题色**（`--accent`，唯一色源）
 - **不支持**：**斜体**（`*x*` / `_x_`）—— 本项目 CJK 字体（NotoSansSC）**无 italic 变体**，
 reportlab 会**静默忽略** `<i>`（ 实测）；**行内 code**（反引号）—— 渲染时
 **剥离反引号、保留内容**（不渲染为等宽体）
 - **不支持时的行为**：一律**不报错**、按上述降级；⚠️ 斜体标记会**字面残留** ⇒ **勿写**
 - **用量约束**：`==强调==` **每页 ≤ 3 处**（过多即噪声，反而削弱腔调）
- ⚠️ **渲染契约两条警示（v2.24.0）—— 两处均不丢内容、不报错，只在渲染后看图才发现**：
 1. **表头信息（`>` 引用行）的值必须单行** —— 值换行 ⇒ 网格撑高 ⇒ 末行**越过 header 背景块被裁字**（字形被切）。
 2. **含 `### ` meta 的节，其正文必须写成 `- ` bullet** —— 裸行会被归入「节段落」，而模板**先渲段落、再渲条目**
 ⇒ 正文被**上提到该节全部条目之前**（**公司简介**跑到所有公司标题前面 = 典型场景）。

### 素材覆盖清单（生成 02 时必做 · v2.41.3）

**时机**：02 写完（working 版）之后、导出 PDF 之前。定稿若做过删减，导出前再跑一次。

```bash
python scripts/check_resume_volume.py <包目录>/02_resume_cn.md
```

**两级输出**

| 输出 | 含义 | 处置 |
|---|---|---|
| **① 用量对照** | 逐节中文字数 vs 历史定稿**中位数**（默认扫 `resume-outputs/*/deliverables/02_resume_cn_final.md`，排除本包） | **以「合计」行为准**：< −20% ⇒ 偏空（回查是否漏用素材）；> +25% ⇒ 偏满（回查是否重复 / 注水）。**节级只作参考** —— `技能与认证` / `职业定位` / `核心能力` 属风格节，字数取决于写法偏好（详列 vs 概列可差 2 倍），已按实测方差设**分节容忍带**，勿因单节告警就改稿 |
| **② 素材覆盖** | 解析 `03_projects.md` 的每个 `## 项目 N：`，按中文片段最长公共子串判是否在简历中出现 | `[ ]` 项**逐条填理由**（见下） |

**硬约束（防它退化成注水工具）**

1. **无字数目标**：探针只说「比你自己的历史包薄」，**不产出「补到 X 字」**；`[ ]` **不等于**必须补
2. **无锚点不入稿**：任何补充须能指到真源（`03_projects.md` 项目 N 第几条 / `02_timeline.md` 某段），指不到的删
3. **「不适配」是合法结论**：允许留白。判据是「这条素材落在目标岗的动词上吗」，不是「还差多少字」
4. **改写 ≠ 使用**：素材进了简历但角度改写过度（原事实被削弱或替换）⇒ 记「已用但改写过度」并复核
5. **命中非语义**：LCS 只是字面匹配 —— 命中不代表用对了，`[ ]` 也不必然等于漏用，均须人工复核

**落点 = `01_jd_match_report.md` 附录 C**（`[ ]` 项理由必填，写「不适配：…」也可）

```markdown
## 附录 C：素材覆盖清单

| 真源项目 | 是否入稿 | 落在简历哪一节 | 未用 / 改写理由 |
|---|:--:|---|---|
| 项目 A 〈项目代号〉 | 是 | 项目经历对应条 | — |
| 项目 B 〈项目类别〉 | 否 | — | 不适配：无对应业务对象 |
```

⚠️ **模板不改**：附录 C 只写进**本包 01 报告**，`pack_templates/01_jd_match_report_template.md` **不新增**该节 —— 否则所有历史包的 01 都会因「产物缺节」被 `format-source-consistency` 判为新增告警（回溯性污染）。

### Delivery Checklist（投递前核对清单）

- [ ] PII 真实值已填（[XX] → 真实公司/姓名/电话/邮箱）
- [ ] 无内部推理字段（注释 / TC / D 标注 / 版本号）
- [ ] 数字与 Career DNA 一致（量化结果未漂移）
- [ ] **年限字段按渠道取值表**（真源 = `02_timeline.md` 年限口径：头部**默认不显示** / 定位段**两值并列** / 打招呼**不写年数** / 背调用总量；禁把<行业>年限填进「工作年限」字段）
- [ ] 职业定位仍来自 07（未漂移）
- [ ] 长度 1-2 页
- [ ] **素材覆盖清单已填**（v2.41.3）：`check_resume_volume.py` 跑过 · `[ ]` 项在 01 附录 C 均有理由 · 补充项均带真源锚点
- [ ] 格式：日期格式统一、无乱码
- [ ] **投递形态 L3**（v2.40.2）：`02_resume_cn_final.md` 标题 = `# [姓名]`；无 `## 基本信息` / `## 求职意向`；核心能力 **1–3 行 · 4–6 词**；工具名附注 ≤ 2 处、每处仅 1 工具、须 `04` 有独立条目（机检 `final-shape-contract` 同判据）
- [ ] **出包后检查按 L1→L2→L3→L4 走**（v2.41.2 / v2.41.4 · 见下节），**禁止**直接对含真值产物「看图」
- [ ] **中英一致性已过机检**（v2.41.4）：`check_resume_i18n.py` 差异 = 0（骨架 / 条目数 / 段落数 / 量化）；专名拼写与语义方向按 L3「三个固定动作」人工核过

### 出包后检查（隐私分流 · v2.41.2 · **强制**）

投递件 PDF / DOCX / HTML **含真实 PII**（姓名 / 电话 / 邮箱 / 照片）。**检查方式本身是泄漏通道** —— 把页面渲染成图再交给视觉模型，等于把真实身份送进推理侧。曾有事故即此路径（含照片的页面被读取、姓名被复述）。

**四级检查 · 按序执行，不得跳级**

| 级 | 手段 | 能查什么 | 接触真值 |
|---|---|---|---|
| **L1 结构** | `python scripts/check_pdf_layout.py <pdf>` | 页数 / 上下左右留白 / 内容占比 / 头部行结构（块数 + x 区间）/ 越界 / 末页偏空 | **否**（只出坐标数字） |
| **L2 断行** | `python scripts/check_pdf_kinsoku.py <pdf>` | 行首标点（**v2.41.2 起默认只报页码 + 厘米坐标**） | **否**（原文须 `--show-text`） |
| **L3 中英** | `python scripts/check_resume_i18n.py <02> <03>` | 骨架（H2/H3 数）/ 条目数（bullet + **裸行段落**）/ 量化数字逐条比对 / 标题漏译 | **否**（只出定位与数字 token） |
| **L4 观感** | 渲染后看图 | 美观 / 视觉重心 / 配色 / 照片清晰度 | **是 ⇒ 必须先脱敏** |

**红线（违反即事故）**

1. **禁止**对含真值的 `02_resume_cn_final.pdf/.docx/.html` 直接看图（`ViewImage` / 截图 / 先转 PNG 再读）
2. L4 必须走**匿名渲染**：`--identity none` 输出到 `/tmp`（图中只有 `[姓名]/[电话]`），**看完立即删除**
3. 禁止把真值渲染图存入 `resume-outputs/`（项目内只允许 `.md/.html/.pdf/.docx` 产物本身）
4. `--show-text` **只允许**配合匿名渲染件使用
5. 回复 / 日志 / CHANGELOG **禁止复述**真实姓名 / 电话 / 邮箱 —— 一律 `[姓名]/[电话]/[邮箱]`

**L1 判据 → 处置**

| 观察 | 处置 |
|---|---|
| `越界块 > 0` | **P0**，先修（裁字 / 溢出），不得投递 |
| 首页「行1 块数 > 1 且各块 y 不等」 | 求职意向折行 ⇒ **精简岗位名**（不缩字号兜底） |
| 首页头部行数 ≠ 1 + 信息行数 | 信息未按 2 列网格排 ⇒ **项数取偶数** |
| 行首标点 > 0 | 改写该处词序（治标，每包重做） |
| `末页底部留白 > 8cm`（探针自动提示） | **不阻断**；二选一：补**真源内已有**素材（禁注水）或压页 |

**L3 判据 → 处置（中英一致性 · v2.41.4）**

| 探针输出 | 处置 |
|---|---|
| `h2-count` / `h3-count` 不等 | 骨架缺节或多节 ⇒ 补齐对齐，不得跳节 |
| `block-bullets` / `block-paras` 不等 | 某段漏译或多译 ⇒ 逐条对齐（条目数不等时探针**自动跳过该段数字比对**，否则错位必然假阳性） |
| `number-drift` | **P0（最危险）**：量化漂移会被 HR 当作造假 ⇒ 回真源核数，改错的一侧 |
| `h3-title-short` | 标题漏译（如公司名只写一半）⇒ 补全 |
| `loose-bullets` / `loose-paras` 不等 | 段外条目（技能节等）不齐 ⇒ 补齐 |

**机检抓不到的三类 —— 必须做「三个固定动作」**（每次出 `03` 后逐条过，不靠自觉）：

1. **动词方向**：每条 bullet 的施受方向是否一致 —— 受动语义不可译成施动语义（否则把「被动处境」写成「主动行为」）
2. **限定词完整性**：中文的修饰限定是否都带过去 —— `组织性质 / 权限边界 / 建设阶段 / 时间跨度 / 协作形态`
3. **专名逐个核官方英文**：公司名 / 项目名 / 产品名逐个查官方写法（**拼音错误机检抓不到** —— 漏一个字母仍是合法拼写，而合法拼音可能恰好是另一个地名）

**专名表随包走（不建中央库 —— 否决项 ⑤）**：核对结果写进 `03` 顶部 HTML 注释，下次同公司出包直接复用：

```html
<!-- EN proper nouns verified (YYYY-MM-DD):
     〈公司 A〉 = 〈Company A〉 ｜ 〈项目 B〉 = 〈Project B〉 -->
```

**历史包不适用严格模式**：v2.41.4 之前的 `02`/`03` 格式不统一（TC 标注残留、汉字数字、`100 万`↔`1M` 等），
用 `--lenient` 降噪后仍需人工复核 —— 探针的正确定位是**新包生成时的自检**，不是历史包审计器。

### 导出引擎（scripts/export_resume.py · v2.8.1 HTML 模板驱动）

#### 身份注入（PII 隔离 · v2.40.1 · **默认生效，无需传参**）

渲染时自动把 `[姓名]/[电话]/[邮箱]/[学校]/[起止时间]/[城市]` 替换为真值 —— **在内存替换，源 `02_resume_cn_final.md` 永久保留占位符**。

| 情况 | 行为 |
|---|---|
| `~/.career-manager/identity.yaml` **存在且已填** | **自动注入**，打印 `✅ identity 已注入（N 个字段）` |
| 文件不存在 | 静默跳过，产物保留占位符（不报错、不阻断） |
| 文件存在但值仍含「你的…」等**占位文字** | **拒绝注入 + 警告**（防把「你的姓名」原样印进简历 —— 实测风险：复制 example 未改内容） |
| `--identity none` | 显式禁用（**脱敏演示**、对外样例专用） |
| `--identity /别的/路径` | 用指定文件 |

⚠️ **纪律**：该文件在工作区之外，**AI 禁止读取其内容**（只依赖默认路径或传路径）；不得放入工作区、不得提交、不得发布。
⚠️ **测试纪律**：**禁止在默认路径上做读写测试**（默认路径上的读写可能误覆盖或删除已存在的用户文件）——一律用 `/tmp` 副本 + `--identity /tmp/x.yaml`。

**架构（Template-as-Spec）**：HTML 模板是「设计源」——用户改模板 CSS/结构 = 改设计，渲染脚本零改动。渲染管线：

```
final.md（净化定稿）
 → build_data 结构化（姓名/意向/2×2信息/节/条目）
 → mini_template 渲染 resume_template.html（v1 抽象模板）→ final.html（v2 完整版，可预览）
 → HTML → PDF（Platypus，样式从模板 CSS 变量提取）
 → HTML → DOCX（最简转换，效果可接受部分损失）
```

```bash
python scripts/export_resume.py \
 --input deliverables/02_resume_cn_final.md \
 --format all \
 --photo 证件照.jpg \
 [--template assets/templates/resume-outputs/resume_template.html] \
 [--theme blue] # 可选：覆盖模板 CSS 变量（Track 联动）
```

- **产物**：`deliverables/02_resume_cn_final.html`（v2 完整版：样式+内容）+ `.pdf`（主，保真）+ `.docx`（辅，最简）
- **模板分层**：v1 = `resume_template.html`（占位符 + CSS 变量，用户编辑设计）；v2 = 渲染后的完整版（预览/核对）
- **占位符语法**（`scripts/mini_template.py`，零依赖，支持嵌套 each）：`{{姓名}}` `{{意向}}` `{{#each 信息}}` `{{#each 节}}`（含 `{{标题}}` `{{段落}}` `{{条目}}` `{{meta}}` `{{行}}`）
- **样式控制**：模板 `:root` CSS 变量（--accent/--block-bg/--font/--title-size/--line-spacing/页边距/**--body-indent/--bullet-indent/--heading-space-before/--heading-space-after/--entry-space** 等）——用户改这些 = 改设计；`--theme` 可覆盖配色（Track 联动）
- **样式修改走模板（v2.8.1 样式变量桥）**：所有布局数值（缩进/间距）均由模板 :root 变量驱动，**改模板即可，勿改 py**。例如：缩进改大 → `--body-indent: 56px`；行距 → `--line-spacing: 1.8`。改完跑 `--format all` 三端生效
- **行首标点检漏（v2.24.0）**：出 PDF 后跑 `python scripts/check_pdf_kinsoku.py <pdf>` —— `reportlab` 对 CJK **逐字符断行、无禁则**，且 `U+2060` / `U+00A0` 实测**均无法抑制断行** ⇒ **机制级修复不可行**，改由「**文本层规避 + 出包后检漏**」承载：探针命中 ⇒ **改写该处词序**使标点不落行首（**治标 · 每包需重做**）。⚠️ 探针**只报告、不改文件**，且**不进** `validate_career_dna.py` 闸门链（闸门在 `python3 -S -E` 纯标准库下运行）
- **版式几何探针（v2.41.2）**：出 PDF 后跑 `python scripts/check_pdf_layout.py <pdf> [--rows N] [--json]` —— 只读 **bbox 坐标**、**不读正文、不生成图像**，覆盖页数 / 上下左右留白 / 内容占比 / 首页头部行结构 / 越界块 / 末页偏空提示。可与历史包并列对比（多传几个路径）判断「这一页是不是明显比别人空」。⚠️ 同样**不进**闸门链（依赖 `pymupdf`）
- **行距自动寻优（v2.34.0 · 默认开启）**：`--auto-fit` **默认开**；需要回到固定行距时传 `--no-auto-fit`。⚠️ 开启后模板 `:root` 的 `--line-spacing` / `--entry-space` 退化为**起点值**（会被寻优结果覆盖）——想把某包钉死在固定行距，必须显式传 `--no-auto-fit`，改模板变量不再生效
  - **判据** = **「页数 ≤ `--fit-max-pages`（默认 2）前提下取最大行距」**（行距↑ ⇒ 内容总高↑ ⇒ 页数↑ ⇒ 满足约束的最大值 = 末页留白最小）
  - **两级变量**：① `--line-spacing` ∈ [`--fit-min` 1.26, `--fit-max` 1.60]，从上限往下粗扫 0.06、命中后向上细化 0.005；② 行距顶到上限后，再抬 `--entry-space`（2 → `--fit-entry-max` 14px）
  - **硬边界**：最小行距仍超页数上限 ⇒ **不缩版式**、打印「请删减内容」；**不写第 3 页**。结果落 `deliverables/_render_meta.json`（line_spacing / entry_space / pages / attempts），供回溯
 ⚠️ 只保证**页数**、**不保证断点好看**（条目可能在页底被拆）⇒ 出包后仍须目检孤行。
- **PNG 载体（v2.24.0· opt-in）**：`python scripts/export_resume.py --input …/02_resume_cn_final.md --format png [--png-width 1160]` ⇒ `deliverables/png/…_p{i}.png`（分页，A4 比例）+ `…_long.png`（长图）；`--format png-long` 只出长图；`--png-width 1740` 出 1.5×。**PNG = PDF 的再派生**（**不从 HTML 截图**）；长图走**单张超高页**渲染 ⇒ **无接缝**；⚠️ 长图比例可能**远超平台建议的 16:9**（11 页合册实测 ratio≈15.6）⇒ 会被 App 缩放，**投递默认走分页**。需 `pypdfium2` + `Pillow`（缺失 ⇒ 友善提示不崩）。触发：用户说「要发图 / 截图发 Boss」（**与 Step X 打招呼语分开**）
- **背景系统（v2.8.2）**：页面整体背景 + Header 背景均可用模板变量配置，PDF 由 onPage canvas 绘制、HTML 端 CSS/SVG 同步。页面背景：`--page-bg-type: none|color|image` + `--page-bg-value`（色值或图片路径）+ `--page-bg-opacity`（水印）；Header 背景：`--header-bg-type: color|image|shape` + `--header-bg-value`；形状组合：`--header-shape: rounded|square|wave|slant`（主形状）+ `,block|dots|stripe`（装饰层，逗号分隔 ≤3）；形状参数：`--shape-wave-amplitude/segments/line`、`--shape-slant-angle`、`--deco-block/dots/stripe-*`。背景图资产放 `assets/backgrounds/`
- **结构类约定**（引擎支持，勿改名）：`.header` `.header-left` `.photo` `.name` `.intent` `.contact` `.section` `.section-title` `.entry` `.entry-meta` `ul` `li` `p`（`.shape-layer` 为背景装饰层，引擎自动跳过）
- **docx 最简转换取舍**：保留标题/节/段落/bullet/加粗/颜色/照片；损失圆角背景块/同行横线/形状背景等精细样式（PDF 主保真，docx 可损；背景系统仅 PDF/HTML 生效）
- **二期规划（暂缓）**：`parse_docx_template.py`（用户任意 docx 模板 → HTML v1 自动解析）。当前 v1 模板已定型 + 变量桥覆盖多数样式调整，二期按需再做（换新模板 / 分发后新用户上手时），推荐半自动版（提取 docx 样式规格 → 生成 v1 骨架 + 占位符，用户微调）而非全自动语义识别

### 附件（按 Fit 分层，同走净化）

| Fit | 附件 |
|-----|------|
| Strong（Pack A） | **作品集合册**（案例库 → `09_portfolio_book_final`，**Step 9.6**）｜求职信 = **用户自拟**（素材见 `07_boss_greeting.md`「邮件版」） |
| Moderate（Pack B） | **作品集合册**（同上，有作品集时）｜求职信 = **用户自拟**（素材见 `08_boss_greeting.md`「邮件版」） |
| Stretch/Weak（Pack C/D） | 可选 |

> **作品集附件（v2.23.0 起）**：不再是「一个 Ready 项目 → `portfolio_final.pdf`」的**空声明** —— 改由 **Step 9.6** 产出 **JD 定向案例合册** `deliverables/09_portfolio_book_final.{md,html,pdf,docx}`（源 = `portfolio-outputs/` 案例库，选取规则见 Step 9.6）。

---

## Step 9.6: Portfolio Book（作品集案例合册 v2.23.0）

> **规则唯一定义源 = 本节**；`SKILL.md` / `references/output_contracts.md` 只写指针。
> ⚠️ **P2 内部第 2 个 opt-in 停点** —— 与 Step 9.5 并列（9.5 = 简历定稿 / 9.6 = 合册定稿），**互不依赖**，**不是 Phase Gate**（见 §四个「停」）。

### 目标

把 `portfolio-outputs/` 案例库中**与本 JD 匹配的案例**组装成一本**JD 定向案例合册**，净化后渲染为可投递的 `deliverables/09_portfolio_book_final.*`。解决"作品集附件长期是空声明"的最后一公里问题。

### 触发（opt-in）

Step 9.5 之后，用户说「**出作品集 / 要案例合册**」时进入（opt-in，不自动执行）。

### Phase A：选题 + 草稿（先落 md，停）

1. **L1 案例级**：读 `01_jd_match_report.md` Part 8 的 Portfolio Selection（Top1-3）**+** 案例库（`portfolio-outputs/`）本赛道口径变体
1b. **附录候选**：案例库中 **`kind=doc`** 且**门控命中**的附加资料 ⇒ 以 **`## 附录：{名}`** 追加到**草稿末尾**（**不计入案例数**；**v2.28.0：进目录 · 单独分组 · 样式弱一档** —— 计数与呈现分离）
 - **门控**：`JD Track` ∈ **<行业>赛道白名单**（当前 = `<默认赛道ID>`）；规则真源 `references/portfolio_outputs.md` **§7**
 - **人工加挂**：Gate ③ 可显式**加挂 / 摘除**（如「<行业> · <角色>」这类白名单外赛道）
 - ⭐ **主动提议（v2.28.0）**：当 **门控未命中**、但 `01_jd_match_report` 的**自由文本**显示**目标公司属<行业>**时 ⇒ **必须在 Gate ③ 主动给出「加挂建议」并附实测页数**（`--format pages` 实测**加 / 不加**两版），由 owner 一键决定 —— **禁止沉默略过**。
 ⚠️ **边界**：**门控逻辑不变**（仍绑 `Track` 受控轴 ⇒ **不引入「按行业判定」的不可治理面**）；本条**只把「提议」自动化，「决策」仍归 owner**（同 §7「门控绑受控轴 + 人工覆盖作兜底」）。
 - `Disclosure: 内部` 的材料 ⇒ **不得进附录**（同案例硬拦）
2. **L2 变体级**：JD Track ↔ 案例 `Variant` 匹配（同 `Project` 多变体**只算 1 个案例**）
3. **L3 段级**：`Disclosure` ≤ 出口档（硬）· 案例自带「材料选取指引」· 体量预算（**≤3 案例 / 总页数 ≤12，其中附录 ≤3** —— ）
4. **落草稿**：`resume-outputs/{JD}/09_portfolio_book.md`（= Gate 要给你看的形态）
5. **试渲染取页数**：`python scripts/export_resume.py --input …/09_portfolio_book.md --format pages`
 ⇒ 打印**真实页数 N**（**不落盘**）

### Portfolio Gate（停 · 等用户确认）

| 段 | 内容 |
|---|---|
| ① 选取摘要 | 合册标题 / 案例数 / **预计页数 N（实测）**（**总页数 >12 或附录 >3 须显式放行**）—— 表：`序 / 案例 / Project / Variant / 来源文件 / 选取节 / 页数`；**附录单列一行**（`附录 / 来源文件 / 门控依据 / 页数`，**不计入案例数**）；**门控未命中但目标公司属<行业> ⇒ 追加「加挂建议」一行（建议材料 + 实测页数 加/不加 + 额度校验 附录 ≤3 页 / 总页数 ≤12）** |
| ② 草稿落点 | 路径 + 每案例一句话概览（**附录一行**） |
| ③ 可选动作（三选一） | **(a) 确认出册** ← 默认推荐 / **(b) 调整**（增删案例 / 换变体 / 改选段 / **加挂或摘除附录**）/ **(c) 只留草稿** |

### Phase B：出册（仅在 (a) 后执行）

6. **净化 L1 + L2 + L3a**（披露层）—— 对外版
 - L3a 含 **E19 黑名单机械扫**（<内部指标名1> / <内部指标名2> / <内部指标名3> / <内部指标名4>，含各类自研效率 / 速率类指标）⇒ **命中即中止**
 - `Disclosure: 内部` 的案例 ⇒ **拒绝进对外版（硬拦）**
 - **附录区同受本步约束**（同一套 L1 / L2 / L3a + E19 扫描，**无豁免**）
7. **渲染**：`python scripts/export_resume.py --input …/09_portfolio_book.md --profile portfolio --format all`
 ⇒ `deliverables/09_portfolio_book_final.{md,html,pdf,docx}`
8. **目检 + 报页数**（附录**计入页数**但**不计案例数**）
9. **行首标点检漏（v2.24.0）**：`python scripts/check_pdf_kinsoku.py …/09_portfolio_book_final.pdf` ⇒ 命中即改写该处词序（机制不可行，见 Step 9.5「行首标点检漏」）

> **禁止**：在 Gate 处重复 `01` 报告 §8.6 的匹配理由（**一个结论只出现一次**）。
> **规则真源**：披露分级（L3）/ E19 黑名单 / 案例 schema / 索引契约 → `references/portfolio_outputs.md`。

---

## Step X: Boss Greeting Generation（Boss 打招呼语生成 v1.6.1）

### 目标

将 v1.5.6 最终收敛结果压缩为一条可诱导 HR 回复的首条消息。不重新计算分数。

### 输入字段（仅读取 v1.5.6 收敛值）

| 输入 | 来源 |
|------|------|
| Match Score | `01_jd_match_report.md` 3.1 Match Summary |
| Decision Score | `01_jd_match_report.md` Part 7 Decision Score |
| Greeting Objective + Primary Hook + Safe Evidence + Curiosity Bait | `01_jd_match_report.md` **8.7 Boss Greeting Input Pack** |
| 可用证据 Top1/Top2 | `01_jd_match_report.md` 8.0 |
| HR 风险阶段 | `01_jd_match_report.md` Part 6 |

### Greeting Objective 选择（v1.6.1 升级）

| 条件 | Objective | 版本 |
|------|-----------|------|
| Decision ≥ 80 + HR 风险 Low | Type A: Build Connection | Version A |
| Decision 60-79 + HR 风险 Low-Medium | Type B: Prove Value | Version B |
| Authenticity C/D 或 HR 风险 High | Type C: Break Risk | Version C |
| 有技术亮点 / AI 项目 / 独特经历 | Type D: Spark Curiosity | Version D |
| Match < 40 | 不生成 | — |

### Evidence Selection 规则（v1.6.1 新增）

从 `01_jd_match_report.md` 8.0 Usable Evidence Summary 自动选取：
- Top 1（主证据）：Strength=5 + Distance≤D1
- Top 2（辅证据）：Strength≥4，与 Top 1 不重复
- 备选（Type B 用）：8.0 Secondary
- 安全区（Type C 用）：8.5 Safe Evidence
- 好奇心诱饵（Type D 用）：8.0 中 D2/D3 但 Strength 最高的证据（制造意外感）

### 平台变体（v1.6.1 新增）

| 平台 | 字数上限 | 策略 |
|------|:--:|------|
| Boss 直聘 | 150 字 | 速读友好，一句话价值 + 一个落点（问句 / 陈述 / 邀约，见下 §结尾类型选择） |
| 猎聘 | 200 字 | 半正式，简要匹配 + 行动邀请 |
| 邮件 | 300 字 | 正式商务，完整介绍 + 附简历 |

### 落点判据（v2.41.6 **试行** · 替代 v2.41.5 的句式白名单）

> **沿革**：v1.6.1–v2.41.4 硬性要求「每条以一个问题结尾」（但全库**无任何探针检查问号**，属纸规则）→ v2.41.5 改为三选一，却把陈述限成两种句式 → **v2.41.6 撤回白名单**，只留判据。
> ⚠️ **试行状态**：本条规则**无回执数据支撑**（历史 28 条 Boss 消息全部产生于旧规则下，`Replied` / `Interview` / `Offer` 计数为 0）⇒ 属设计判断，已进**工作区观察池 `OBS-11`**（事件触发型）观察；**一旦反证条件成立即回退**，不视为已定论。

**一句话判据**：消息最后一句必须让招聘者**有话可回**，而「可回」只有三种方向：

| 落点 | 判据（自问） | 句式 |
|---|---|---|
| **问句** | 这个答案真会改变**我去不去**？ | 不限 |
| **陈述** | 这句话对方**能不能说「我不同意」**？ | **不限**（v2.41.6 撤回白名单） |
| **邀约** | 我给的是不是一个**具体、轻量**的动作？ | 不限 |

**为什么撤回句式白名单**（v2.41.5 的「只有两分支覆盖 / 明确判断两种」→ 删除）：
v2.41.5 实测会逼出**违心话** —— 把「这岗是新增还是替补」改写成「新增还是替补对我没差别」，可候选人其实在意。**枚举句式 = 用新模板替代旧模板**，与本规则初衷（反模板化）正相反。改判据后下列句式均合法：
- 条件句：「如果这岗需要有人把三件事串起来，那正是我在做的」
- 自陈句：「我不太会讲漂亮话，但交付这件事我没掉过链子」
- 让渡句：「先别判断我合不合适，聊十分钟您就知道了」

**三条硬约束**：
1. **落点与证据同主题** —— 前面讲机制、结尾问「要不要出差」= 断裂，读起来像探条件（v2.41.6 新增，**替代** v2.41.5「只能一个落点」的全域适用）；
2. **Boss ≤150 字时只留一个落点**；猎聘（~200）/ 邮件（~300）**可留 2 问** —— 正式场景一次问清减少往返（v2.41.5 曾全域限一问，过严）；
3. **落点指向职责/业务，不指向待遇**（默认；**急招 / <用工性质>岗可例外** —— 明说期望薪资反而加速筛选）。

**必拒：无落点** —— 注意这不是「无效陈述」，是**根本没有落点**（无信息、无立场、无动作）。三种典型：
- 空表态：「期待有机会进一步沟通」
- 表决心：「相信我能胜任」
- 客套：「希望有机会聊聊」

### 生成规则

- 禁止使用报告术语（Match Score / Confidence / Risk Funnel 等）
- **结尾须有落点**并按上表自检（问句 / 陈述 / 邀约）；注记里**标一行落点类型即可**，不需要写选择理由（v2.41.6 删，属文档负担）
- 禁止大段经历陈述（首条消息不是简历摘要）
- 不使用弱证据代替 Top1/Top2

### 输出

`resume-outputs/{YYYYMMDD}-{company}-{role}/07_boss_greeting.md`（**Pack A**，A 无 06_gap → greeting 顺位 07）
`resume-outputs/{YYYYMMDD}-{company}-{role}/08_boss_greeting.md`（**Pack B**，B 有 06_gap + 07_upgrade → greeting 顺位 08）

> 编号映射规则见 `references/pack_templates/README.md`。版式骨架见 `references/pack_templates/08_boss_greeting_template.md`。禁止按文件内容逆推编号（upgrade/gap/greeting 的编号由 Pack 结构决定）。

---

## Step 10: Knowledge Update（知识更新）

> **Phase 归属（v2.17.0）**：**10.A / 10.B / 10.C → P1** —— 市场情报与「投不投」无关，**看过就该沉淀**（且新赛道发现依赖观察计数，挡在门后就永不积累）；
> **10.D → v2.29.0 起拆两档**：**D-1「分析即登记」= P1**（`Status/Type = Analyzed`，只留痕、不表态）；**D-2「出包升级」= P2**（`Status = Planned` + `Type = Pack A–D`）。
> 拆分理由（ 实测）：原「10.D = P2 · 只在出包时登记」⇒ **纯分析跑完不留痕** —— 22 个 `resume-outputs/` 目录只有 10 个在索引里（**12 个「只分析」包无名字**）。

### A. 更新 knowledge/role_snapshots/{role_name}.md（v1.4.1 增强 · **P1**）

> **Track 字段契约（v2.14.0）**：`Track（职业赛道）` 为**受控取值** —— 只允许填 `10_career_tracks/` 下的赛道文件名（**不含 `.md`**，如 `rd_pm`）或 `none`；**所有解释一律写 `Track Note（赛道说明）`**（子域限定 / 为何 none / 交叉参考）。**禁止散文、双语括注、斜杠并列**（此前 13 个实例写成 13 条不同的散文，导致人/脚本都归不了组）—— 由 P2 `role-snapshot-schema` 校验。首次建档与后续更新同样适用。

1. 更新 **Common Hiring Intent**：基于本次 Hiring Intent Analysis 合并更新（典型招聘意图）
2. 更新 **Talent Persona**：基于本次 Talent Persona Inference 合并更新（典型画像特征）
3. 更新 **Typical Evidence**：基于本次 Evidence Expectation（含 Ownership/Scope/Impact）合并更新
4. 更新 **Career Background Distribution**：本 Role 常见职业背景分布
5. 更新 **Skill Weight Baseline**（v1.4.1 新增）：基于多次 Skill Weight Analysis 累积各能力的平均权重
6. 更新 **Hiring Intent Trends / Talent Persona Trends / Evidence Trends**（≥3 次观察后）
7. **回写索引 README**（v2.14.0 新增；**v2.17.0 加 `Observed Companies` 列**）：在 `knowledge/role_snapshots/README.md` 的「索引」表登记 / 更新本 Role 一行 ——
 `Role | Track（受控取值） | Observed JD Count | Observed Companies（已观察公司数） | 文件 | 段完整性`，
 并同步「按赛道归组」「缺段待刷新」「新赛道候选」三节。
 - **`Observed Companies` 列 = 本 Role 快照 `Observed Companies` 字段解析出的「不同公司数」**（解析规则见 §Step 10 C 第 7 条），
 **不是 `Observed JD Count`** —— 二者在「同一公司同批次多份 JD」时会显著背离（实测某岗 4 份 JD / 1 家公司）。
 该列是「新赛道发现」的唯一输入，**必须每次回写**。
 - **README 不存在时按本节表头初始化**（表头即结构契约；`knowledge/` 不属 Career DNA SSOT，无需四件套登记），
 并补齐「按赛道归组 / 缺段待刷新 / 新赛道候选 / 别名冲突 / 已处置」各节骨架。
 - 首次建档同样必须登记。**新字段 / 新文件不加回写钩子 = 第一天即脏**（v2.12.0 `01_application_index` 缺 Pack 列
 且 Mode D 从不回写 → 实测 8 个投递包仅登记 2 行的教训）。

### B. 更新 / 建档 knowledge/skill_snapshots/{domain_name}.md（v2.22.0 增强 · **P1**）

> **`domain_name` 取值规则（v2.22.0）**：**唯一取值源 = `04_skill_graph.md` 的 `## Domain 分布总览` 表**。
> 命名 = 取 Domain 值的**英文部分** → 移除 `&` → 转小写 → 连续空白折叠为 `_` → 去首尾 `_`
> （例：`AI & Automation（AI与自动化）` → `ai_automation`）。**禁止自由命名**（与 `Track` 字段同纪律），
> 由 P2 `skill-snapshot-schema` 第 ② 项校验。

**文件不存在时先建档**（v2.22.0 补齐 —— 此前本节只写「更新」、无建档条款，`skill_snapshots/` 由此长期空转）：
按 `assets/templates/knowledge/skill_snapshot.md` 建骨架，**只搬用户数据**（能力名 / `Related Skills`），
**市场情报一律留占位符、禁代填**（口径同 Mode A Step 9.6）。首次建档同样必须登记索引 README。

**每个 Skill 更新**（在同一 Domain 文件内）：

1. 更新 **Aliases**（v1.4.1 新增）：如 JD 中出现该 Skill 的新表述，追加到 Aliases 列表（去重）
2. 更新 **Typical Evidence**：含 Ownership/Scope/Impact 三维度的典型证据形式
3. 更新 **Business Meaning**：该 Skill 在业务中的价值解释
4. 更新 **Related Hiring Intent**：该 Skill 关联哪类招聘意图
5. 更新 **Typical Results**：该 Skill 的典型成果量化方式
6. 更新 **Typical Ownership**：基于多次 Evidence Expectation 的 Expected Ownership 均值
7. **回写索引 README**（v2.22.0 新增）：在 `knowledge/skill_snapshots/README.md` 的「索引」表登记 / 更新本 Domain 一行 ——
 `Domain（能力域） | 能力数 | Observed JD Count | 文件 | 段完整性`，并同步「未建档 Domain」「缺段待刷新」两节。
 - **README 不存在时按本节表头初始化**（表头即结构契约；`knowledge/` 不属 Career DNA SSOT，无需四件套登记）。
 - 首次建档同样必须登记。**新文件 / 新字段不加回写钩子 = 第一天即脏**（同 10.A 第 7 条与
 v2.12.0 `01_application_index` 的教训）。

### C. 更新 career-dna/10_career_tracks/{track}.md（v1.4.2 增强 · **P1**）

1. 重新计算 **Track Confidence Breakdown**：Evidence Strength / Role Snapshot Validation / Market Demand 三分量
2. 更新 **Validation Status**：基于 JD 频率和覆盖比例判定 Validated / Emerging / Uncertain
3. 更新 **Market Validation**：本次 JD 是否验证了该 Track 的市场需求
4. 更新 **Matched Hiring Intent**：哪些 Hiring Intent 被本次 JD 覆盖
5. 更新 **Evidence Strength**：基于 Evidence Expectation 评估证据强度（Strong / Moderate / Weak）
6. 更新 **Market Demand Signals / Recent JD Coverage / Market Signal**
7. **新赛道发现（New Track Discovery v2.17.0）** —— 本步的**常驻分支**：`Track: none` 的快照**无 track 可更新**，
 发现链路此前正是在此处断掉（「新赛道」只能靠人读 README 时才被想到）。**每次观察后必须执行**：

 - **候选池** = 所有 `Track（职业赛道）` 取值为 `none` 的 Role Snapshot（用户侧 `knowledge/role_snapshots/`，
 索引见其 README 的「按赛道归组 · `none` 组」与「新赛道候选」表）。
 - **判据** = **同一快照内「已观察的不同公司数」≥ 3**。**计量单位是公司数，不是 JD 数** ——
 同一公司在同一批次放出 N 份同类 JD 只算 **1** 个市场信号
 （实测某岗 4 份 JD 全部来自同一公司同一批次；若按 JD 数计该岗早已「达标」，而它实际只有 1 家雇主）。
 - **计法** = 解析该快照的 `Observed Companies` 字段（受控格式见下）—— **剥离 `` 括注后**按 ` · ` / `+` / `、` 切分；
 `unknown`（JD 未标注公司）**不计入**；**括注内提及的关联方不计入**（母公司 / 客户不算独立观察）。
 - **动作**：
 - **未达标** → 在 README「新赛道候选」表更新本 Role 的已观察公司数与「距阈值」列（`3 - N`）；
 - **达标** → 在 README「新赛道候选」表把该行状态改为 `⚠️ 建议评估`，并**在会话中主动提示用户**：
 「`{role}` 已跨 3 家公司观察，是否评估新建赛道？」——**并给出观察依据**（哪几家、各多少份 JD）。
 - **边界（硬）**：**建不建新赛道由人拍板**。本步**只登记候选与提示**，**禁止**自动创建 / 修改
 赛道文件（新建赛道属 career-dna 写入，须走 Mode A/B 契约；赛道置信度是用户侧判断，不是脚本结论）。
 - **`none` 不是「废弃」**：它是**未命中已登记赛道**，本身就是发现信号（实测 5/12 快照为 `none`）。
 - **`Observed Companies` 受控格式**：字段值 = **公司名**（多家用 ` · ` 或 `+` 分隔），
 每家的说明写在紧跟其后的 `` 括注内（证码 / 城市 / 隶属 / 规模）；**括注内容不计入公司计数**；
 JD 未标注公司 → 写受控值 `unknown`（**不计入**），推断理由写括注。
 **禁止**把说明写成 ` · ` 分隔的平铺串（会被解析成另一家公司 → 误触发新赛道发现）。
 由 P2 `role-snapshot-schema` 第 ④ 项校验。

#### C-1. 已分类快照的**轨内子域登记**（v2.41.0 新增）

> **为什么加这一步**：`role_snapshots/README.md` 的「新赛道候选」表**只统计 `Track = none`** ——
> 一个快照一旦被贴上赛道标签，就**再也不会被重新审视**（机制只防「漏掉全新方向」，
> 不防「现有赛道内部变杂」）。某赛道下的若干快照长期累积
> 零机制提示，直到人工复核才被挖出 ⇒ 需要一个**已分类项的复查位**。

**动作**（每次新建 / 更新 Role Snapshot 后执行）：

1. 取该快照的 `Track` 值；为 `none` ⇒ **本步不适用**（归「新赛道候选」表）
2. 在 `career-dna/10_career_tracks/README.md` 的 **`## 轨内子域清单`** 段，找到该 Track 行：
 - 该快照**尚未登记** ⇒ 在该行「子域清单」列追加一个子域条目（形态描述 + `` `快照名` `` + 来源公司）
 - 该快照**已登记** ⇒ 更新该条目（形态描述 / 公司随观察更新）
3. 同步更新该行「**子域数**」列 = 该行实际列出的子域条目数
4. 同步更新该行「**证据可复用性**」与「**拆轨信号**」两列：
 - **拆轨信号**的取值 = `不拆（复核日期）` / `⚠️ 建议评估` / `观察中（原因）`
 - **建不建新赛道仍由 owner 拍板**（同 10.C 第 7 条的硬边界：只登记与提示，**禁止**自动建赛道）
5. **维护约定**：与 `role_snapshots/README.md` 同批维护；子域 = 该快照的**形态**（做什么），
 **不是行业、不是公司、不是职级**

**机械校验**（v2.41.0 起）：P2 **`track-subdomain-registry`** —— 正向（已贴标签的快照是否登记过）
+ 反向（清单登记的名字是否在总表 / Track 是否一致）+ 计数（声明子域数 vs 实际列出数）三项。
**缺文件 ⇒ skip 不报**（用户侧尚未建立该段时不得刷屏）。

> ⚠️ **判据边界**：该检查**只判注册完整性，不判语义** —— 「子域之间证据是否可复用」
> 仍是**人工判断**，**没有**可靠的机械指标（实测：
> 同赛道快照的 Core Skills 中文 bigram 包含度在**所有**赛道一律偏低，
> 含已判「不拆 · 证据可复用性高」的赛道亦然 ⇒ 任何阈值都会**全量误报**）。
> ⇒ **禁止**用「Core Skills 重合度」类自动判据替代人工判断。

### D. 回写投递索引（v2.12.0 新增 · **v2.29.0 拆两档**）

> **为什么拆**（ 勘出）：原「10.D = P2 · 只在出包时登记」⇒ **纯分析跑完不留痕**，22 个 `resume-outputs/` 目录只有 10 个在索引里。
> 拆法：**分析即登记（P1）** + **出包升级（P2）**。

#### D-1. 分析即登记（**P1** · 每次 Mode D 分析完成都执行）

在 `application-tracker/01_application_index.md` 登记 / 更新一行：

1. `Status` = **`Analyzed`**，`Type` = **`Analyzed`**，`Last Update` = 当日
2. `Pack` = `../resume-outputs/{YYYYMMDD}-{company}-{role}/`（**即使只有 `01` 报告也填**，便于反查）
3. Company / Role 必填；Industry / City / Salary / Source 缺失填 `—`（**禁推测填充**）
4. 已存在同 Company + Role 行 → **原地更新**，不重复添加
5. **三列分析结论（v2.39.0）** —— 同批填 `Track` / `Match` / `Outcome`：
   - `Track` = 本包 `01_jd_match_report.md` 头部**「报告元信息表」Track 行**的受控值（赛道文件名 / `none`）。**单一值**（交叉关系写 `Notes`）；该表是 `Track` 的唯一落盘位置（头部 HTML 注释只留指针）
   - `Match` = 该报告 **§3.1 `Overall Match Score`**，0–100 整数。⚠️ **禁填 `Decision Score`**（含 HireProbability，不同源）；**岗位合批包**（一包多岗、各岗分值不同）填 `—`
   - `Outcome` = **一律填 `—`** —— P1 阶段尚未真实投递（`Status ≤ Planned`）；真实反馈由 Mode E 按 §E2 写入
   - 三列定义真源 = `assets/templates/application-tracker/01_application_index.md` 字段说明；闸门 = P2 `application-track-schema`

#### D-2. 出包升级（**P2** · 生成 `02`–`09` 材料时执行）

1. `Status` = `Planned`，`Type` = `Pack A` / `Pack B` / `Pack C` / `Pack D`
2. `Last Update` = 当日；其余字段按实际补齐
3. `Status` 由 **Mode E** 在真实触达后流转为 `Greeted`（只发消息未投简历）/ `Applied`（已投简历）及以后；**Mode D 两者都不写**
 （否则「已备包」与「已投递」混淆，并虚高 Mode C Step 6 的市场验证率统计）

### Knowledge Update 逻辑总结（v1.4.2）

```
JD
↓
Talent Persona → Role Snapshot（Skill Weight Baseline + Persona Statistics）
 ↓
Evidence Expectation → Skill Snapshot（建档 Mode A Step 9.6 / 更新：Typical Evidence + Aliases + Ownership 均值）
 ↓
Career Track（Track Confidence Breakdown + Market Validation + Recent JD Coverage）
```

---

## Important Rules（重要规则 v1.4）

1. **JD 不只是技能列表**。每个 JD 背后有 Hiring Intent、Talent Persona、Evidence Expectation 三层深度信息。
2. **Talent Persona 优先于技能匹配**。先推理"要什么样的人"，再做"能力匹配"。
3. **Evidence 是连接器**。Talent Persona → Evidence Expectation → Career DNA Evidence 形成完整证据链。
4. **JD Match Report 是完整分析档案**。保存 6 部分完整推理过程，不只存匹配结果。
5. **Knowledge 层积累推理结果**。Role Snapshot 不只记录职责，更记录 Hiring Intent 和 Talent Persona 的趋势。
6. **resume-outputs 按次隔离**。`{YYYYMMDD}-{company}-{role}/` 子目录。
7. **Targeted Discovery 严格控制**。最多 10 个问题，不长时间盘问。
