# Fallback Strategy for J7a NULL and J9 Unknown

## Problem

J7a (Year 1 Total — Degree Program) is a COMPUTED field with formula `J7a = J2a + J3 + J9m`. The sub-components are drawn from three different sources: J2a is extracted by LLM, J3 is extracted by LLM, and J9m is a system-computed field derived from J9. When any sub-component is NULL, the entire J7a becomes NULL, which triggers the frontend to display "Contact for pricing" with an enquiry CTA. However, the original issue raises a valid question: which specific sub-component's NULL caused J7a NULL — and does that distinction matter for the user experience?

G13 (Estimated Monthly Living Cost) is a COMPUTED field. J9 (Average Meal Cost) is an LLM-extracted Tier 2 field. When J9 = "unknown", the system cannot compute G13 via the formula `G13 = J9 / 30`. The question is how to handle this unknown state for G13 specifically, as it has direct UX implications (the per-meal cost display on the card view).

## Recommended Solutions

**Option A — Strict NULL chain with full "Contact for pricing" fallback**
J7a NULL chain is strictly enforced: any sub-component (J2a / J3 / J9m) being NULL causes J7a NULL. Frontend always shows "Contact for pricing" + enquiry CTA when J7a is NULL. No partial data is displayed for J7a. This is the simplest and most consistent approach.

**Option B — Partial data display when sub-components are partially available**
When J2a and/or J3 are available but J9m is NULL, display the known components on the card (e.g., "Tuition: ¥X, Accommodation: ¥Y") and only show "Contact for pricing" for the missing J9m portion. This provides more signal to the user when most costs are known.

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 90 | J2a | Degree Program Tuition | 学历教育学费 |
| 92 | J3 | Accommodation Fee | 住宿费 |
| 94 | J7a | Year 1 Total — Degree Program | 首年总费用（学历） |
| 97 | J9 | Average Meal Cost | 平均餐费 |
| 98 | J9m | Est Monthly Meal Cost | 预估月餐费 |

> Quote from original issue: "J9 (monthly living cost) = 'unknown' → how to compute G13 (per-meal cost)?"

**Option C — Province-level median fallback for G13 when J9 is unknown**
When J9 is NULL/unknown, derive G13 from a new `province_living_costs` table using `province_living_cost_median`. This table is updated manually once per year by the data team. This provides a reasonable estimate for all schools lacking J9 data, rather than leaving G13 blank or marking it as unknown.

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 65 | G13 | Estimated Monthly Living Cost | 月生活费(元) |
| 97 | J9 | Average Meal Cost | 平均餐费 |

## 问题（中文）

J7a（首年总费用——学历项目）是一个计算字段，公式为 `J7a = J2a + J3 + J9m`。其中 J2a（学历教育学费）和 J3（住宿费）由 LLM 直接抽取，J9m（预估月餐费）由系统从 J9 派生计算而来。当任一子组件为 NULL 时，J7a 整体即为 NULL，前端触发"联系获取报价"（Contact for pricing）并展示咨询按钮。然而原始 issue 提出的问题是：究竟哪个子组件的 NULL 导致 J7a 为 NULL——这个区分对用户体验是否有意义？

G13（月生活费估算）是一个计算字段。J9（平均餐费）是一个由 LLM 抽取的 Tier 2 字段。当 J9 = "未知"时，系统无法通过公式 `G13 = J9 / 30` 计算 G13。问题在于：当 J9 未知时，G13 如何处理——这直接影响卡片视图中的每餐餐费展示。

## 推荐方案（中文）

**方案 A — 严格的 NULL 链条，"联系获取报价"全量回退**
严格遵循 J7a 的 NULL 链条：任一子组件（J2a / J3 / J9m）为 NULL 即导致 J7a 为 NULL。前端在 J7a 为 NULL 时统一展示"联系获取报价"和咨询按钮，不展示任何部分数据。这是实现最简单、最一致的处理方式。

**方案 B — 部分数据可展示时，展示已知组件**
当 J2a 和/或 J3 已知、但 J9m 为 NULL 时，在卡片上展示已知的费用数据（如"学费：¥X，住宿费：¥Y"），仅对缺失的 J9m 部分展示"联系获取报价"。这样在大部分费用已知时能提供更多信息给用户。

**方案 C — J9 未知时，使用省级生活费中位数作为 G13 回退值**
当 J9 为 NULL/未知时，从新增的 `province_living_costs` 表中取 `province_living_cost_median` 来计算 G13。该表由数据团队每年手动更新一次。这样可以为缺少 J9 数据的院校提供一个合理的估算值，而不是将 G13 留空或标记为未知。

---

## Glossary

> **fallback**: 回退方案，主值不可用时使用的替代计算路径
> **sub-component**: 子组件，构成复合/计算字段的各个单项（如 J2a、J3、J9m 都是 J7a 的子组件）
> **CTA (Call to Action)**: 行动号召，引导用户点击按钮或发送咨询的提示文案
> **median**: 中位数，一组数据排序后的中间值，用于数据未知时的统计默认值
> **incommensurable**: 不可比较，无法在同一尺度上衡量——不同单位使直接比较无意义

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
| --- | --- | --- |
| fallback | 回退方案、备选策略（主值缺失时使用的替代计算路径） | fallback |
| sub-component | 子组件（组成复合字段的各个单项） | sub-component |
| CTA (Call to Action) | 行动号召（引导用户点击按钮或发送咨询的提示文案） | Call to Action |
| median | 中位数（一组数据按大小排序的中间值） | median |
| COMPUTED | 计算字段（由其他字段派生，非 LLM 直抽） | computed |
| LLM | 大语言模型（用于数据抽取） | LLM |
