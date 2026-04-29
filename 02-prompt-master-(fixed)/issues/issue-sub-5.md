# 11 LLM Fields — Hallucination Risk is NULL, Retry Strategy Undefined

## Problem

The `Hallucination Risk` column is NULL for 11 LLM-sourced fields in the data pipeline. Since Hallucination Risk is the routing signal that determines downstream retry behavior on extraction failure, a NULL value means the pipeline has no actionable response when these fields fail to extract.

| seq | Field ID | EN Label | ZH Label | Tier | Source |
|---|---|---|---|---|---|
| 17 | C2 | Program Directory | 专业目录 | NULL | LLM |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | NULL | LLM |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 | NULL | LLM |
| 36 | E2 | International Student Count | 留学生人数 | NULL | LLM |
| 48 | F2 | Application Deadline | 报名截止日期 | NULL | LLM |
| 54 | F8 | How to Apply | 报名方式 | NULL | LLM |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 | NULL | LLM |
| 73 | H8 | Surrounding Area | 校园周边 | NULL | LLM |
| 75 | I2 | Faculty Count | 教职工总数 | NULL | LLM |
| 83 | K2 | Average Starting Salary | 平均起薪 | NULL | LLM |
| 100 | M2 | Phone | 联系电话 | NULL | LLM |

The documented risk-to-action mapping is:

| Risk value | Recommended action on extraction failure |
|---|---|
| H (High) | Queue immediately for manual review — no auto-retry |
| M (Medium) | Retry up to 2 times, then queue for manual review |
| L (Low) | Retry 1 time, accept result directly |

With NULL risk values, the pipeline cannot determine which action path to take. This is especially critical for M2 (Phone) and K2 (Average Starting Salary), where fabricated data directly misleads students on high-stakes decisions. I2 (Faculty Count) is additionally unprotected because it has neither a risk rating nor a Validation Rule — LLM-fabricated numbers bypass both safety nets simultaneously.

## Recommended Solutions

**Option A — Data team backfills all 11 risk ratings; NULL routes to conservative path**

Data team reviews each of the 11 fields and assigns H/M/L risk ratings based on factual sensitivity. Minimum bar: M2 and K2 must be rated H. The pipeline treats NULL as immediate-manual-queue (conservative path) until ratings are filled.

- Pros: Eliminates undefined behavior; prioritizes high-stakes fields; pipeline has safe default during backfill
- Cons: Requires data team workload; backfill may take time before all 11 are resolved

**Option B — Treat NULL as H (High) by default across all 11 fields**

The 11 NULL fields are treated as High risk unconditionally, routing to immediate manual queue on failure, without waiting for explicit data team backfill.

- Pros: Fastest to implement; zero dependency on data team scheduling; safe by default
- Cons: Overkill for lower-stakes fields (H2, H8, F8, F2); could flood manual queue with non-critical items; does not fix the root cause (missing explicit ratings)

**Option C — Staged approach: assign H to the 4 highest-stakes fields first, defer the rest**

Prioritize M2, K2, I2, and C2 (phone, salary, faculty count, program directory) with explicit H ratings immediately. The remaining 7 fields remain NULL and continue using the current undefined fallback until data team can review them.

- Pros: Addresses the most critical fields quickly; reduces manual queue load vs Option B; creates clear next steps for remaining 7
- Cons: Incomplete solution; 7 fields still have undefined retry behavior; risk of the deferred items being forgotten

## 问题（中文）

数据流水线中，有 11 个来源为 LLM 的字段在 `Hallucination Risk`（幻觉风险）列的值为 NULL。Hallucination Risk 是路由信号，用于决定抽取失败时的重试策略。一旦该值为 NULL，流水线在遇到这些字段抽取失败时将无法做出可执行的响应。

| 序号 | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---|---|---|---|---|
| 17 | C2 | Program Directory | 专业目录 | NULL | LLM |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | NULL | LLM |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 | NULL | LLM |
| 36 | E2 | International Student Count | 留学生人数 | NULL | LLM |
| 48 | F2 | Application Deadline | 报名截止日期 | NULL | LLM |
| 54 | F8 | How to Apply | 报名方式 | NULL | LLM |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 | NULL | LLM |
| 73 | H8 | Surrounding Area | 校园周边 | NULL | LLM |
| 75 | I2 | Faculty Count | 教职工总数 | NULL | LLM |
| 83 | K2 | Average Starting Salary | 平均起薪 | NULL | LLM |
| 100 | M2 | Phone | 联系电话 | NULL | LLM |

文档中的风险值与处理动作映射关系为：

| 风险值 | 抽取失败时的推荐处理动作 |
|---|---|
| H（高） | 立即进入人工队列——不自动重试 |
| M（中） | 最多重试 2 次，之后进入人工队列 |
| L（低） | 重试 1 次，直接接受结果 |

由于风险值为 NULL，流水线无法确定应走哪条处理路径。这对 M2（联系电话）和 K2（平均起薪）尤为关键——虚假数据会直接误导学生在高决策风险场景下的判断。I2（教职工总数）更是处于双重无保护状态：该字段既没有风险评级，也没有 Validation Rule，LLM 捏造的数字可同时绕过两道安全网。

## 推荐方案（中文）

**方案 A — 数据团队补全全部 11 个字段的风险评级；NULL 暂时路由至保守路径**

数据团队逐一审核 11 个字段并根据事实敏感度赋予 H/M/L 风险值。最低要求：M2 和 K2 必须评为 H。在评级补全前，流水线将 NULL 视为立即进入人工队列（最保守路径）。

- 优点：消除未定义行为；优先处理高风险字段；补全期间流水线有安全默认值
- 缺点：需要数据团队投入工作量；补全前流水线行为仍受限制

**方案 B — 将 11 个 NULL 字段默认视为 H（高风险）**

11 个风险值为 NULL 的字段无条件被视为高风险，抽取失败后直接进入人工队列，无需等待数据团队显式补全评级。

- 优点：实施最快；不依赖数据团队排期；默认安全
- 缺点：对低风险字段（H2、H8、F8、F2）过于激进；可能使人工队列涌入大量非关键项；未解决根本问题（缺失显式评级）

**方案 C — 分阶段方案：优先为 4 个最高风险字段赋予 H，其余暂缓**

立即为 M2、K2、I2、C2（电话、薪资、教职工数、专业目录）四个最高风险字段赋予显式 H 评级。其余 7 个字段保持 NULL，继续使用当前未定义的回退逻辑，直至数据团队完成审核。

- 优点：最快解决最关键字段；相比方案 B 减少人工列队压力；为剩余 7 个字段明确后续行动
- 缺点：方案不完整；7 个字段的重试行为仍未定义；存在被遗忘的风险

---

## Glossary

> **routing signal**: 路由信号（triggers downstream processing path; here, determines which retry action to take on extraction failure）
> **fabrication**: 捏造（LLM generating content when source information is insufficient）
> **gating**: 门控（decision point that determines whether processing enters a specific branch）
> **conservative path**: 最保守路径（defaults to the safest/most expensive action when uncertain, here: immediate manual queue）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| routing signal | 路由信号（触发下游处理路径的依据） | routing signal |
| fabrication | 捏造（信息不足时生成内容） | fabrication |
| gating | 门控（决定是否进入某个处理分支） | gating |
| Hallucination Risk | 幻觉风险等级（LLM 抽取字段的真实性可信度评级） | Hallucination Risk |
| Tier 1 | 一级字段（最高优先级） | Tier 1 |
| conservative path | 最保守路径（不确定性时默认最安全/最高成本的动作） | conservative path |
