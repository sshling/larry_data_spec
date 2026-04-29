# 13 LLM Fields — No Fallback Prompt Defined for Primary Prompt Failure

## Problem

When a primary LLM prompt times out, produces a parsing error, or returns low-confidence output, the extraction pipeline has no defined recovery path. Thirteen fields have no fallback prompt at all — if their primary prompt fails, the field silently becomes NULL with zero recovery attempt. The 13-system-prompt series describes a retry gradient concept, but no concrete fallback text exists for any of these 13 fields; the gradient has no payload.

**Affected fields (all Source = LLM, Fallback Prompt = NULL):**

| seq | Field ID | EN Label | ZH Label | Tier |
|-----|----------|----------|----------|------|
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 | 1 |
| 17 | C2 | Program Directory | 专业目录 | NULL |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | NULL |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 | NULL |
| 36 | E2 | International Student Count | 留学生人数 | NULL |
| 48 | F2 | Application Deadline | 报名截止日期 | NULL |
| 54 | F8 | How to Apply | 报名方式 | NULL |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 | NULL |
| 73 | H8 | Surrounding Area | 校园周边 | NULL |
| 75 | I2 | Faculty Count | 教职工总数 | NULL |
| 83 | K2 | Average Starting Salary | 平均起薪 | NULL |
| 89 | L6 | International Quality Marks | 国际质量认证 | NULL |
| 100 | M2 | Phone | 联系电话 | NULL |

## Recommended Solutions

**Option A — Data team supplies fallback prompts for all 13 fields**
The data team provides a simplified or constrained version of the primary prompt for each of the 13 fields, acting as the secondary extraction strategy when the primary fails. This is the only option that restores actual field values rather than NULL.

- Pros: Recovers meaningful data on primary-prompt failure; keeps the retry gradient concept actually implementable.
- Cons: Requires data team effort; fallback prompts are additional prompt engineering work.

> Primary failure without a defined fallback means the field value becomes NULL without any recovery attempt.

**Option B — Document NULL-as-failure as the default behavior, enqueue to unverified list**
Establish a convention: if Fallback = NULL and the primary prompt fails, write NULL to the field AND enqueue the record to an `unverified` list for manual review. Document this as the default failure behavior in 13-system-prompt.

- Pros: No extra prompt engineering required; provides a human-review safety net.
- Cons: Field remains NULL in the database until manual review; does not recover data automatically.

> Without fallback text, the retry gradient is a design with zero implementation — it cannot be encoded in the pipeline.

**Option C — Hybrid: simplified fallback prompts + NULL-enqueue fallback**
For Tier 1 fields (B5, E2, M2), prioritize getting data team to provide fallback prompts. For Tier NULL fields, fall back to the NULL-enqueue convention.

- Pros: Focuses limited data team effort on highest-priority fields; lower-priority fields still get a safety net.
- Cons: Inconsistent recovery strategy across tiers; still requires some data team effort.

> For Tier 1 fields, a missing value degrades the data product at the highest-priority extraction targets.

## 问题（中文）

当主 LLM 提示词超时、解析出错或返回低置信度结果时，数据抽取流水线没有定义的恢复路径。有 13 个字段完全没有 Fallback Prompt（备用提示词）——如果它们的主提示词失败，该字段将静默变为 NULL，零恢复尝试。13-system-prompt 系列描述了递进式重试策略（retry gradient）的概念，但这 13 个字段中没有任何一个存在具体的 Fallback Prompt 内容——该梯度设计没有实质可执行的部分。

**涉及的 13 个字段（Source = LLM，Fallback Prompt = NULL）：**

| 序号 | 字段ID | 英文名 | 中文名 | Tier |
|------|--------|--------|--------|------|
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 | 1 |
| 17 | C2 | Program Directory | 专业目录 | NULL |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | NULL |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 | NULL |
| 36 | E2 | International Student Count | 留学生人数 | NULL |
| 48 | F2 | Application Deadline | 报名截止日期 | NULL |
| 54 | F8 | How to Apply | 报名方式 | NULL |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 | NULL |
| 73 | H8 | Surrounding Area | 校园周边 | NULL |
| 75 | I2 | Faculty Count | 教职工总数 | NULL |
| 83 | K2 | Average Starting Salary | 平均起薪 | NULL |
| 89 | L6 | International Quality Marks | 国际质量认证 | NULL |
| 100 | M2 | Phone | 联系电话 | NULL |

## 推荐方案（中文）

**方案 A — 数据团队为 13 个字段提供 Fallback Prompt**
数据团队为每个字段提供主提示词的简化版或约束版，作为主提示词失败时的次级抽取策略。这是唯一能让字段在主提示词失败后恢复实际数值的方案。

- 优点：主提示词失败时能恢复有意义的字段值；使递进式重试策略真正可编码到流水线中。
- 缺点：需要数据团队投入额外工作；Fallback Prompt 本身也是提示词工程。

> 主提示词失败且无 Fallback Prompt，字段值直接变成 NULL，无任何恢复尝试。

**方案 B — 约定 NULL 即失败，默认写入 NULL 同时加入人工审核队列**
约定规则：当 Fallback = NULL 且主提示词失败时，向字段写入 NULL，同时将记录加入 `unverified` 队列等待人工审核。在 13-system-prompt 中记录此为默认失败行为。

- 优点：无需额外的提示词工程；提供人工审核安全网。
- 缺点：字段在人工审核前保持 NULL；无法自动恢复数据。

> 没有 Fallback Prompt，递进式重试策略只是一个无法编码到流水线中的空壳设计。

**方案 C — 混合策略：Tier 1 提供 Fallback Prompt，Tier NULL 用 NULL-enqueue 兜底**
对 Tier 1 字段（B5、E2、M2）优先让数据团队提供 Fallback Prompt；对 Tier = NULL 的字段使用 NULL-enqueue 约定作为兜底。

- 优点：将有限的数据团队精力集中在最高优先级字段；较低优先级字段仍有安全网。
- 缺点：不同 Tier 的恢复策略不一致；仍需部分数据团队投入。

> Tier 1 字段缺失值会降低最高优先级抽取目标的数据产品质量。

---

## Glossary

> **fallback prompt**: 备用提示词（主提示词失败时的次级策略）
> **retry gradient**: 递进式重试策略（逐次简化提示词层次）
> **payload**: 可执行的部分（设计概念的实质内容）
> **recovery path**: 完整的数据恢复路径
> **silent NULL**: 失败后静默写入的 NULL 值

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| fallback prompt | 备用提示词（主提示词失败时的次级策略） | fallback prompt |
| retry gradient | 递进式重试策略（逐次简化） | retry gradient |
| payload | 可执行的部分（设计概念的实质内容） | payload |
| recovery path | 完整的数据恢复路径 | recovery path |
| silent NULL | 失败后静默写入的 NULL 值 | silent NULL |
| Tier 1 | 一级字段（最高优先级） | Tier 1 |
| enqueue | 加入队列（等待处理） | enqueue |
