# Application Tracker（投递追踪表）

> Aligns to: v2.24.0
<!--
v2.0 Application CRM — 只记录真实市场反馈，不自动学习，不自动优化。
快速浏览全部投递状态，类似飞书表格。

字段说明：
- Apply Date: 投递日期 (YYYY-MM-DD)
- Company: 公司名
- Industry: 行业（游戏 / SaaS / 互联网 / 金融 / 制造业 ...）
- Role: 投递岗位
- City: 城市
- Salary: JD 薪资范围
- Source: 投递平台（Boss / 猎聘 / 内推 / 官网 / 邮件）
- Status: 当前状态（见 02_status_definitions.md）
- Type: 产物类型（受控）—— `Analyzed`（仅 `01` 报告）/ `Pack A` / `Pack B` / `Pack C` / `Pack D`；
 由**产物文件集确定性判定**，不靠 `Note` 猜
- Pack: 该投递的产物目录，相对本文件填 ../resume-outputs/{YYYYMMDD}-{company}-{role}/
 由 Mode D **分析即登记**（`Analyzed` 行同样填路径，便于反查）；未生成任何文件时填 —
- Last Update: 最近一次状态变更日期（由 Mode E 维护）
- Next: **下一步动作**（一句话；有截止日就带日期，如「<日期> 无回 → 发 D 版」）。未投行填 `—` 或「可选：待投」
- Note: **≤ 40 字**、会改变判断的一条事实（如「<用工性质>，投前须确认编制」）
  - **`Match` 列与 `Decision` 是两个不同的数**：`Match` 列记 `01` §3.1 Overall Match Score；`Decision` 记 Decision Score。
    两者都要用且不同时，`Note` 写成 **`Decision ##·<卡点>`**（如「Decision ##·<卡点>，投前确认编制」）—— **不新增 Decision 列**（列宽已 16 项，且 Decision 仅在决策时看）。
  - **不写 Fit 标签**（`Strong` / `Moderate` / `Stretch`）—— 它可从 Decision 分推导，写进 `Note` 只是重复；要写就写**为什么落在这一档**（卡点）。
  - **不写「仅分析（未出 Pack）」之外的过程话术**（如「P1 未出包」「Pack B 已出」）—— `Type` / `Pack` 两列已表达。

> **`Note` 为什么不写长内容（更名 + 限长）**：原 `Notes` 单行曾累积 **700–1200 字**，
> 混写评分判断 / 缺口清单 / 出包记录 / 导出验收（页数、行首标点、留白 cm）/ 返修历史 / 分数不重算声明
> ⇒ 台账退化为工作日志，且这些信息**在别处本来就有**。各自归属：
> 评分判断 → 包内 `01` Part 7｜缺口 → `06_gap_analysis.md`｜导出验收与返修 → 当日日志｜治理声明 → 本表头写一次
> **唯一该留在台账的是「下一步做什么」** ⇒ 新增 `Next` 列承载。

**三列分析结论（v2.39.0）** —— 这三列是「投递结果 → 赛道推荐」回路的数据源，
缺了它们 Mode D 的分析结果就只用一次、无法汇总：

- Track: 受控取值 = `10_career_tracks/` 下赛道文件名（不含 `.md`）/ `none` / `—`
  来源 = 对应 `01_jd_match_report.md` 头部「报告元信息表」的 Track 行；**单一值**，交叉关系写 `Note`
- Match: 0–100 整数 / `—`，**必须等于** `01` 报告 §3.1 Overall Match Score
  ⚠️ **不得填 Decision Score**（后者含 HireProbability，两者不同源）；岗位合批包（多岗一包）填 `—`
- Outcome: 受控枚举 `—` / `NONE` / `SCREEN` / `INTERVIEW` / `REJECT` / `OFFER`
  与 `Status` 分工：**Status = 我的动作**（Analyzed/Planned/Applied…），**Outcome = 对方反馈**
  未真实投递（Status ≤ Planned）一律填 `—`，**禁止预填**

Status 语义：**分析完成即登记为 `Analyzed`（v2.29.0 · P1 钩子）**；决定投递并出包后升级为 `Planned`；
**只发打招呼语、未投简历 ⇒ `Greeted`；已投简历 ⇒ `Applied`**（v2.41.11 拆分，判据 = 简历有没有出去）；之后由 Mode E 流转为 `Viewed` 及以后。
⇒ **`resume-outputs/` 每个目录都必须在本表出现**（漏登记 = 索引失真）。

**行序规则（追加式）**：
- **新行加在末尾；已有行永不移动** —— 状态变更只改该行的单元格（Status / Outcome / Next / Last Update / Note）；
- ⇒ **行序 = 登记顺序，不是时间顺序**；查「最近更新」请看 `Last Update` 列，**不要看位置**；
- **为什么不动行**：本表 `Note` 长、行宽大，剪切整行再粘贴的实测风险是 Notes 被截断、单元格串行（如 Match 值串到别家公司）；追加式只做**单元格级修改**，出错面小得多；
- **代价（已知并接受）**：逆序长期存在，本表不能当时间轴浏览，只能当台账查询。
- **两段分工（加看板）**：`## 投递看板` = 只列 `Applied` 及以后，解决「在跟的几条散在全量表里」；`## 台账` = 全量 + 追加式，供反查与 `resume-outputs/` 对账。**看板行数受限于真实投递数（个位数）**，故允许双写；若某天真实投递超过 15 条，改为脚本从台账生成、取消手工维护。
-->

## 投递看板（只看这一段）

> **收录 / 移出规则** → `02_status_definitions.md` §「看板收录与移出」：收录 = `Status` ≥ `Greeted` **且** `Next` ≠ `—`；移出 = 结案（或 `NONE`）**且** `Next` = `—`。**移出 ≠ 删除台账行**。
> **只列真实投递过的岗位**（`Status` ≥ `Greeted`，即已与对方真实接触）。`Planned` / `Analyzed` **不进看板** —— 它们是「备料 / 仅分析」，不是「在跟的」，留在下方台账。
> **双写代价**：状态变化需同时改本表与台账。**为什么可接受**：只有真实投递才进来（`Planned` 不进），行数增长极慢 —— 实测 34 行台账里仅 **2 行**真实投递。

| 公司 | 岗位 | 投递日 | 状态 | 结果 | 下一步 |
|---|---|---|---|---|---|
| [公司A] | [岗位A] | [YYYY-MM-DD] | Applied | — | [<日期> 无回则发 D 版] |
| [公司B] | [岗位B] | — | Rejected | 简历筛选被拒 | 已结案；[下一步动作] |

---

## 台账（全量 · 追加式）

| Apply Date | Company | Industry | Role | City | Salary | Source | Status | Type | Pack | Track | Match | Outcome | Next | Last Update | Note |
|------------|---------|----------|------|------|--------|--------|--------|------|------|-------|-------|---------|------|-------------|------|
| [YYYY-MM-DD] | [公司D] | [行业] | [岗位D] | [城市] | — | Boss | Analyzed | Analyzed | ../resume-outputs/{YYYYMMDD}-{company}-{role}/ | `[track]` | [0-100] | — | — | [YYYY-MM-DD] | 仅分析（未出 Pack） |
| [YYYY-MM-DD] | [公司A] | [行业] | [岗位A] | [城市] | [15-30K] | Boss | Planned | Pack A | ../resume-outputs/{YYYYMMDD}-{company}-{role}/ | `[track]` | [0-100] | — | 可选：待投 | [YYYY-MM-DD] | 认证考取后再投 |
| [YYYY-MM-DD] | [公司B] | [行业] | [岗位B] | [城市] | [20-35K] | 内推 | Applied | Pack B | — | `[track]` | [0-100] | SCREEN | 等一面通知 | [YYYY-MM-DD] | 一面通过 |
| [YYYY-MM-DD] | [公司C] | [行业] | [岗位C] | [城市] | [18-25K] | [20K] | 猎聘 | Rejected | Pack A | — | `[track]` | [0-100] | REJECT | [YYYY-MM-DD] | 行业经验不足 |
