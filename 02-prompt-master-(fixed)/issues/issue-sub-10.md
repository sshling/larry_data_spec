# 15 LLM Fields with NULL Batch Group — Extraction Scheduling Gap

## Problem

The extraction pipeline runs in 12 batches per college (120 total LLM calls). Batch Group is the routing key that assigns each field to a batch. Fifteen LLM fields have no Batch Group assigned — without it, the field is invisible to the scheduler and has no guaranteed extraction slot.

Fields missing Batch Group: C2, D2, D8, D10, E2, F2, F8, G2, H2, H8, I2, J6, K2, L6, M2

Three Tier 1 fields are in this list:

| seq | Field ID | EN Label | ZH Label | Tier | Source |
|---|---|---|---|---|---|
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | 1 | LLM |
| 56 | G2 | City | 城市 | 1 | LLM |
| 93 | J6 | Regional Cost Level | 区域费用水平 | 1 | LLM |

G2 (City) is a **foundation field**: 7+ downstream location fields depend on G2 for normalization. If G2 is missing, all its dependents produce incorrect data — a cascading error from a single NULL Batch Group.

D8 and J6 additionally use a non-standard Hallucination Risk encoding of `MEDIUM` (not `H/M/L`). This means they fail both the batch routing logic AND the risk-routing logic simultaneously — doubly unroutable.

> A field without Batch Group is invisible to the scheduler. A foundation field invisible to the scheduler breaks every field that depends on it.

## Recommended Solutions

**Option A — Assign Batch Group to all 15 fields immediately, route D8/J6 via fallback logic**

Assign Batch Group values to all 15 NULL fields now. For D8 and J6 (which use `MEDIUM` encoding and do not fit the `H/M/L` switching logic), add a fallback branch: if risk encoding is neither H nor M nor L, route to batch 12 (last resort).

| seq | Field ID | EN Label | ZH Label | Tier |
|---|---|---|---|---|
| 17 | C2 | Program Directory | 专业目录 | NULL |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | NULL |
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | 1 |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 | NULL |
| 36 | E2 | International Student Count | 留学生人数 | NULL |
| 48 | F2 | Application Deadline | 报名截止日期 | NULL |
| 54 | F8 | How to Apply | 报名方式 | NULL |
| 56 | G2 | City | 城市 | 1 |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 | NULL |
| 73 | H8 | Surrounding Area | 校园周边 | NULL |
| 75 | I2 | Faculty Count | 教职工总数 | NULL |
| 93 | J6 | Regional Cost Level | 区域费用水平 | 1 |
| 83 | K2 | Average Starting Salary | 平均起薪 | NULL |
| 89 | L6 | International Quality Marks | 国际质量认证 | NULL |
| 100 | M2 | Phone | 联系电话 | NULL |

Pros: all fields become visible to the scheduler; Tier 1 fields get extraction slots now; cascading error on G2 is prevented.
Cons: Tier=NULL fields get Batch Group before their Tier is confirmed — if later upgraded to Tier 1, batch assignment may be wrong; D8/J6 `MEDIUM` encoding requires extra conditional branch in scheduler.

**Option B — Fix Tier 1 immediately, defer Tier=NULL until Tier backfill is done**

Assign Batch Group only to D8, G2, J6 (the three Tier 1 fields). Leave the 12 Tier=NULL fields without Batch Group until their Tier level is confirmed via the backfill process. Meanwhile, the scheduler treats NULL-Tier fields as "unconfirmed" and does not schedule them.

Pros: no field gets a premature Batch Group assignment; Tier 1 extraction is unblocked.
Cons: 12 fields remain unschedulable until Tier backfill completes; G2 cascading error is not fully resolved for Tier=NULL dependents.

**Option C — Prioritize foundation fields G2 and C2, then assign Tier 1**

Give G2 (foundation field, Tier 1) the lowest-numbered batch — it must be extracted before any of its 7+ dependents. Give C2 (Program Directory) the second batch, since C2 is the foundation for C4, C8, and C9 (all Tier 1). Remaining Tier 1 fields (D8, J6) get the next available batches.

| seq | Field ID | EN Label | ZH Label | Batch Priority |
|---|---|---|---|---|
| 56 | G2 | City | 城市 | 1 (first) |
| 17 | C2 | Program Directory | 专业目录 | 2 |
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | 3 |
| 93 | J6 | Regional Cost Level | 区域费用水平 | 4 |

Pros: foundation fields are scheduled first, preventing cascading errors; C2 unblocks C4/C8/C9 which are all Tier 1; order is logically grounded.
Cons: does not address the 12 Tier=NULL fields; C2 Tier is NULL — if confirmed Tier 1 later, priority is correct; if Tier 2/3, batch 2 was wrong.

---

## 问题（中文）

数据提取流水线按 12 个批次运行（每院校 120 次 LLM 调用）。Batch Group 是将每个字段分配到特定批次的路由键。15 个 LLM 字段没有 Batch Group 赋值——没有它，该字段对调度器不可见，没有确定的提取槽位。

缺失 Batch Group 的字段：C2、D2、D8、D10、E2、F2、F8、G2、H2、H8、I2、J6、K2、L6、M2

其中包含三个 Tier 1 字段：

| 序号 | 字段ID | 英文名 | 中文名 | Tier | 来源 |
|---|---|---|---|---|---|
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | 1 | LLM |
| 56 | G2 | City | 城市 | 1 | LLM |
| 93 | J6 | Regional Cost Level | 区域费用水平 | 1 | LLM |

G2（城市）是一个**基础字段**：7 个以上的下游位置字段依赖 G2 进行标准化。如果 G2 缺失，所有依赖它的字段都会产生错误数据——这是因单一 NULL Batch Group 导致的级联错误。

D8 和 J6 额外使用了非标准的 Hallucination Risk 编码 `MEDIUM`（不是 `H/M/L`）。这意味着它们同时触发了批次路由逻辑失败和风险路由逻辑失败——双重不可路由。

> 没有 Batch Group 的字段对调度器不可见。调度器不可见的基础字段会导致所有依赖它的字段产生错误数据。

## 推荐方案（中文）

**方案 A — 立即为全部 15 个字段赋值 Batch Group，D8/J6 走 fallback 逻辑**

现在就给全部 15 个 NULL 字段分配 Batch Group 值。对于使用 `MEDIUM` 编码（不匹配 `H/M/L` 切换逻辑）的 D8 和 J6，添加一个 fallback 分支：如果风险编码既不是 H 也不是 M 也不是 L，则路由到 batch 12（最后救济槽）。

| 序号 | 字段ID | 英文名 | 中文名 | Tier |
|---|---|---|---|---|
| 17 | C2 | Program Directory | 专业目录 | NULL |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | NULL |
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | 1 |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 | NULL |
| 36 | E2 | International Student Count | 留学生人数 | NULL |
| 48 | F2 | Application Deadline | 报名截止日期 | NULL |
| 54 | F8 | How to Apply | 报名方式 | NULL |
| 56 | G2 | City | 城市 | 1 |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 | NULL |
| 73 | H8 | Surrounding Area | 校园周边 | NULL |
| 75 | I2 | Faculty Count | 教职工总数 | NULL |
| 93 | J6 | Regional Cost Level | 区域费用水平 | 1 |
| 83 | K2 | Average Starting Salary | 平均起薪 | NULL |
| 89 | L6 | International Quality Marks | 国际质量认证 | NULL |
| 100 | M2 | Phone | 联系电话 | NULL |

优点：所有字段对调度器可见；Tier 1 字段立即获得提取槽位；防止 G2 的级联错误。
缺点：Tier=NULL 字段在 Tier 确认前就获得了 Batch Group——若后续升级为 Tier 1，批次分配可能错误；D8/J6 的 `MEDIUM` 编码要求调度器增加额外的条件分支。

**方案 B — 立即修复 Tier 1 字段，Tier=NULL 字段等 Tier 确认后再处理**

仅给 D8、G2、J6（三个 Tier 1 字段）分配 Batch Group。12 个 Tier=NULL 字段暂不分配，等待 Tier 级别确认完成。在此期间，调度器将 NULL-Tier 字段视为"未确认"，不进行调度。

优点：不会有字段获得过早的 Batch Group 赋值；Tier 1 提取流程解封。
缺点：12 个字段在 Tier 补全完成前保持不可调度状态；G2 级联错误未完全解决（Tier=NULL 依赖方仍在等待）。

**方案 C — 优先处理基础字段 G2 和 C2，再处理其余 Tier 1**

给 G2（基础字段，Tier 1）最低批次号——它必须在任何 7+ 个下游依赖字段之前提取。给 C2（专业目录）第二个批次，因为 C2 是 C4、C8、C9（均为 Tier 1）的基础。其余 Tier 1 字段（D8、J6）获得接下来的可用批次。

| 序号 | 字段ID | 英文名 | 中文名 | 批次优先级 |
|---|---|---|---|---|
| 56 | G2 | City | 城市 | 1（最先） |
| 17 | C2 | Program Directory | 专业目录 | 2 |
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | 3 |
| 93 | J6 | Regional Cost Level | 区域费用水平 | 4 |

优点：基础字段优先调度，防止级联错误；C2 解封 C4/C8/C9（三者均为 Tier 1）；优先级有逻辑支撑。
缺点：未解决 12 个 Tier=NULL 字段的问题；C2 的 Tier 为 NULL——若后续确认为 Tier 1，优先级正确；若确认为 Tier 2/3，batch 2 的分配就错了。

---

## Glossary

> **foundation field**: 基础字段（其他字段依赖它进行数据标准化或规范化）
> **cascading error**: 级联错误（因缺失基础字段导致所有下游字段产生错误数据）
> **doubly unroutable**: 双重不可路由（同时缺乏批次分配和非标准风险编码）
> **extraction slot**: 提取槽位（LLM 调用计划中分配给特定字段的调度位置）
> **routing key**: 路由键（决定字段所属批次的标识符）
> **switching logic**: 条件分支逻辑（根据风险编码切换路由的判断逻辑）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| Batch Group | 批处理分组（决定字段属于哪个提取批次的路由键） | Batch Group |
| foundation field | 基础字段（其他字段依赖它进行数据标准化） | foundation field |
| cascading error | 级联错误（因缺失基础字段导致所有下游字段产生错误数据） | cascading error |
| doubly unroutable | 双重不可路由（同时缺乏批次分配和非标准风险编码） | doubly unroutable |
| extraction slot | 提取槽位（LLM 调用计划中分配给特定字段的调度位置） | extraction slot |
| routing key | 路由键（决定字段所属批次的标识符） | routing key |
| switching logic | 条件分支逻辑（根据风险编码切换路由的判断逻辑） | switching logic |
| Tier 1 | 一级字段（最高优先级） | Tier 1 |
| Hallucination Risk | 幻觉风险（LLM 提取字段的数据质量风险等级） | Hallucination Risk |
| LLM | 大语言模型抽取字段（非直采，由 LLM 从文本中提取） | LLM (Large Language Model) |
| NULL Batch Group | 未分配批处理分组（字段对调度器不可见，无法参与提取） | NULL Batch Group |