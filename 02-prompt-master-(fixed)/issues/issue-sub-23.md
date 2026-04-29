# Hallucination Risk × Tier — Missing Decision Matrix for Scheduling

## Problem

In the 02-series data pipeline, two orthogonal axes govern how a field is handled: **Tier** (priority level, 1–3) and **Hallucination Risk** (extraction reliability, H/M/L). The current design uses Tier only to determine **scheduling priority** (when in the batch sequence the field is extracted), while Hallucination Risk is recorded as a label but has **no defined routing behavior** in the pipeline.

The result: a high-risk Tier 1 field (e.g., M2, K2) and a low-risk Tier 1 field receive identical treatment — same retry count, same fallback policy, same manual enqueue threshold. No rule anywhere in the 13-series documents states "H-risk Tier 1 fields require dual-LLM voting" or "H-risk Tier 1 fields get 3 retries instead of 1." Without an explicit decision matrix, the pipeline cannot be audited for risk-adjusted behavior; it is implicitly treating all Tier 1 fields the same regardless of extraction risk.

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 83 | K2 | Average Starting Salary | 平均起薪 |
| 100 | M2 | Phone | 联系电话 |

## Recommended Solutions

**Option A — Add "Risk × Tier Decision Matrix" in 13-system-prompt (full backfill)**

Define retry count, fallback trigger threshold, and manual enqueue threshold for each (Tier × Risk) combination in `13-system-prompt.md`. Requires backfilling the Hallucination Risk column for all 101 fields (or at minimum the Tier 1 set).

- **Pros**: Complete, auditable, future-proof — every combination has a defined behavior
- **Cons**: Labor-intensive; needs data team to classify all Tier 1 fields (H/M/L) in xlsx before matrix can be implemented

> "In 13-system-prompt, add a section specifying retry count, fallback trigger threshold, and manual enqueue threshold for each (Tier × Risk) combination."

**Option B — Apply adaptive defaults based on field criticality without explicit Hallucination Risk labeling**

For fields that are identity-critical or financially-sensitive (M2, K2), automatically escalate retry count and add an extra validation pass. Risk level is inferred from field semantics, not from the Hallucination Risk column. No backfill needed.

- **Pros**: Low implementation cost, works immediately without xlsx changes
- **Cons**: Implicit logic is harder to audit; decision criteria (which fields qualify) still needs documentation; does not address the full matrix of all (Tier × Risk) combinations

**Option C — Defer matrix, document the gap as a known design debt**

Leave the Hallucination Risk column as informational metadata; do not add routing behavior yet. Acknowledge in `14-review-findings.md` that "Risk × Tier interaction is not yet modeled in the pipeline" so future implementers are aware.

- **Pros**: Zero extra work now; keeps the door open for future refinement
- **Cons**: M2 and K2 remain unprotected against hallucination; no decision matrix means no accountability for how high-risk Tier 1 fields are handled

---

## 问题（中文）

在 02 系列数据流水线中，字段的处理方式由两个正交维度决定：**Tier**（优先级，1–3）和 **Hallucination Risk**（抽取可靠性，H/M/L）。当前设计仅用 Tier 决定**调度优先级**（字段在批次顺序中的抽取顺序），而 Hallucination Risk 虽然被记录为标签，却**没有任何路由行为定义**。

结果：高风险的 Tier 1 字段（如 M2、K2）与低风险的 Tier 1 字段受到完全相同的处理——重试次数相同、回退策略相同、人工入队阈值相同。13 系列文档中没有任何规则写明"H-risk Tier 1 字段需要双 LLM 投票"或"H-risk Tier 1 字段获得 3 次重试而非 1 次"。缺少显式决策矩阵，流水线无法接受风险调整行为的审计——它隐含地将所有 Tier 1 字段一视同仁，无论抽取风险高低。

| 序号 | 字段ID | 英文名 | 中文名 |
| --- | ------ | ------ | ------ |
| 83 | K2 | Average Starting Salary | 平均起薪 |
| 100 | M2 | Phone | 联系电话 |

## 推荐方案（中文）

**方案 A — 在 13-system-prompt 中增加"风险 × Tier 决策矩阵"（需全量回填）**

在 `13-system-prompt.md` 中为每种 (Tier × Risk) 组合定义重试次数、回退触发阈值和人工入队阈值。需要为全部 101 个字段回填 Hallucination Risk 列（至少先覆盖 Tier 1 字段集）。

- **优点**：完整、可审计、经得起未来考验——每种组合都有明确定义的行为
- **缺点**：劳动密集；需要数据团队在 xlsx 中先完成所有字段的 H/M/L 分类，矩阵才能落地

**方案 B — 基于字段关键性自动应用自适应默认值，无需显式 Hallucination Risk 标注**

对于身份敏感或财务敏感的字段（M2、K2），自动提升重试次数并增加一道额外验证。风险等级从字段语义推断，不依赖 Hallucination Risk 列。无需回填。

- **优点**：实施成本低，可立即生效，不需要 xlsx 改动
- **缺点**：隐式逻辑更难审计；决策标准（哪些字段符合条件）仍需文档化；不能覆盖全部 (Tier × Risk) 组合矩阵

**方案 C — 暂缓矩阵，将 gap 记录为已知设计债务**

保留 Hallucination Risk 列为信息性元数据，暂不增加路由行为。在 `14-review-findings.md` 中注明"风险 × Tier 交互尚未在流水线中建模"，让未来实施者知晓此缺口。

- **优点**：眼下零额外工作；为未来优化保留空间
- **缺点**：M2 和 K2 仍不受幻觉保护；无决策矩阵意味着无法问责高风险 Tier 1 字段的处理方式

---

## Glossary

> **decision matrix**: 决策矩阵（行与列交叉确定每种组合处理方式的网格）
> **dual-LLM voting**: 双 LLM 投票（两个模型独立生成后取共识结果）
> **fallback trigger threshold**: 回退触发阈值（触发备用方案的条件阈值）
> **Hallucination Risk**: 幻觉风险等级（字段抽取结果的可靠性分级：H 高 / M 中 / L 低）
> **incommensurable**: 不可通约的（不同量纲无法直接比较）
> **manual enqueue threshold**: 人工入队阈值（超过该阈值则转为人工处理）
> **retry count**: 重试次数（抽取失败后重新尝试的次数上限）
> **risk-adjusted behavior**: 风险调整行为（根据风险级别变化的处理策略）
> **scheduling priority**: 调度优先级（字段在批次提取顺序中的先后位置）
> **Tier**: 优先级等级（字段重要性分级：Tier 1 最高，Tier 2/3 递减）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
| --- | --- | --- |
| decision matrix | 决策矩阵（行与列交叉确定每种组合处理方式的网格） | decision matrix |
| dual-LLM voting | 双 LLM 投票（两个模型独立生成后取共识结果） | dual-LLM voting |
| fallback trigger threshold | 回退触发阈值（触发备用方案的条件阈值） | fallback trigger threshold |
| Hallucination Risk | 幻觉风险等级（字段抽取结果的可靠性分级：H 高 / M 中 / L 低） | Hallucination Risk |
| incommensurable | 不可通约的（不同量纲无法直接比较） | incommensurable |
| manual enqueue threshold | 人工入队阈值（超过该阈值则转为人工处理） | manual enqueue threshold |
| retry count | 重试次数（抽取失败后重新尝试的次数上限） | retry count |
| risk-adjusted behavior | 风险调整行为（根据风险级别变化的处理策略） | risk-adjusted behavior |
| scheduling priority | 调度优先级（字段在批次提取顺序中的先后位置） | scheduling priority |
| Tier | 优先级等级（字段重要性分级：Tier 1 最高，Tier 2/3 递减） | Tier |