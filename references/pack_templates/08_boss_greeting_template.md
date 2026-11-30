<!-- ============================================================
 模板：08 Boss Greeting（打招呼语）
 适用：Pack A → 落盘 07_boss_greeting.md（A 无 gap 文件）
      Pack B → 落盘 08_boss_greeting.md（B 有 06_gap + 07_upgrade，greeting 顺位 08）
      Pack C → 可选生成
 归纳自：[某真实投递包A]（唯一含 08 的完整实例）+ mode_d Step X/8.5-8.10 + output_contracts v1.6.3
 生成时机：Mode D Step 8.5-8.10（Evidence Routing → Platform Strategy → Greeting Strategy → Humanization）
 数据来源：01 报告 8.0（可用证据）/ 8.1（Type 推荐）/ 8.7（素材包）+ Part 6（HR 风险）
 关键禁出：不输出全部 Type 版本 / 不用内部评分术语 / 结尾须有**落点**且与证据同主题（问句·陈述·邀约三选一，句式不限；判据见 `mode_d` §Step X 落点判据）/ 不堆材料
============================================================ -->

# Boss Greeting: {{公司}} {{岗位名}}

<!-- 头部注释行1：<!-- v1.6.3 Greeting Humanization · Type {{X}} (Recommended) + Type {{Y}} (Alternative) · {{date}} --> -->
<!-- 头部注释行2：<!-- 决策依据：Decision {{N}} · HR 风险 {{Low/Med/High}} · Primary 证据 {{名称}} (D{{N}}/Strength {{N}}) --> -->

## 决策摘要（Why Recommended）

```yaml
Recommended Type: Type {{A/B/C/D}} — {{名称}}
Why Recommended:
  - Match Basis: Decision {{N}}（{{Fit 档}}）+ Authenticity {{Level}}
  - Evidence Basis: Primary = {{证据名}}（D{{N}}/Strength {{N}}）
  - Risk Basis: HR {{Low/Medium/High}}——{{一句话风险依据}}
Why Alternative (Type {{Y}}):
  - Switch Condition: {{若发 Recommended 后 N 天未回 → 切换}}
  - Difference: {{语气/证据/策略差异}}
```

---

<!-- H3 命名硬约束（v2.41.13 · 闸门 format-source-consistency 会校验）：
     ① 推荐变体**必须**写成 `### Recommended（Type B-1 · 名称）`，**不得**写成 `### B-1（默认 · 名称）`；
     ② `B-1` 只是「本包内第一个 B 变体」的序号，**不是全局默认策略** —— 各包 B-1 含义不同
        （如 机制型 / 交付结果型），写成「默认」会被读成固定标签；
     ③ 同包其余 B 变体写 `### Type B-2（名称）` / `### Type B-3（名称）`；
     ④ 备选写 `### Alternative（Type D · 名称）`。
     旧格式包（无 H3 或只有 `### Why Recommended`）不在此约束内，按「历史不回补」跳过。 -->

## Boss 直聘（60-120 字 · 1 句价值 + 1 个落点）

### Recommended（Type {{X}} · {{名称}}）


> {{逐字消息：1 句价值证明（Primary 证据量化）+ 1 个落点}}

- 字数：~{{N}} 字 ✓ 短句 ✓ 无 AI 连接词 ✓ 落点 = {{问句/陈述/邀约}} ✓ 与证据同主题 ✓
- Tone Notes：{{语气说明 + 价值锚点 + 规避项}}

### Alternative（Type {{Y}} · {{名称}}）

> {{逐字消息：好奇钩子版}}

- 字数：~{{N}} 字 ✓ 好奇钩子 = {{钩子内容}}
- Tone Notes：{{如何把短板/好奇转为有证据的域}}

---

## 猎聘（~200 字 · 半正式 · 匹配 + 行动邀请）

> {{逐字消息：开头(我是谁+城市) → 证据段(2-3 量化锚点) → 匹配点明示 → 行动邀请}}

- Tone：{{半正式、能力证据化、行动邀请明确}}
- 禁忌：{{不做的承诺}}

---

## 邮件版（~300 字 · 正式 · **供用户自拟求职信参考**）

<!-- v2.24.0：本 skill **不产出** `cover_letter_final`（无渲染路径）⇒ 本段 = **素材**，
     用户需要求职信时自行取用 / 改写（版式自定）；deliverables/ **不落**该文件。 -->

> 主题：应聘 {{岗位}} — {{姓名}} · {{一句话经验标签}}
> 尊敬的招聘负责人：
>
> {{正文：自我介绍 → 核心证据（量化）→ 匹配呼应 JD 职责 → 短板处理（方法论迁移）→ 请求}}
> {{姓名}}
> 电话：[电话] ｜ 邮箱：[邮箱]

---

## 使用规则（Do / Don't）

- **Do**：{{用 Top1/Top2 证据 / 结尾有落点且与证据同主题（判据见 `mode_d` §Step X 落点判据）/ 字数控制}}
- **Don't**：{{不提无证据域 / 不装懂 / 不用旧职能/岗位 自我标签 / 不用报告术语 / 不堆材料}}
