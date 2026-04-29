# E2 — Weak vs Strong Constraint, xlsx vs 11 Series Wording Mismatch

## Problem

E2 (International Student Count) is the count of international students enrolled. E1 (International Student Enrollment Status) indicates eligibility: 1 = eligible, 2 = eligible with restrictions, 3 = not eligible.

Two authoritative documents specify contradictory constraint wording for E2 when E1=3:

| Document | Wording | Constraint Strength |
|---|---|---|
| xlsx Cross-Validation column | "If E1=3, E2 should be 0 or NULL" | Weak — "should", NULL accepted |
| 11-cross-validation (historical) | "If E1=3, E2 must = 0" | Strong — "must", NULL rejected |

The word "should" versus "must" and the treatment of NULL versus 0 are unresolved. Additionally, NULL and 0 carry different business semantics: NULL means not yet verified (data has not been collected); 0 means confirmed zero (the school has no eligible international programs and this is a positive assertion). Conflating the two produces incorrect "known zero" records when the reality is "unknown".

If the ingest validation layer follows the weak constraint (xlsx) but downstream code expects strict zero, a silent mismatch corrupts analytics. Data team and developers each reference a different document, leading to opposing implementation assumptions.

> seq | Field ID | EN Label | ZH Label
> --- | --- | --- | ---
> 35 | E1 | International Student Enrollment Status | 是否招留学生
> 36 | E2 | International Student Count | 留学生人数

## Recommended Solutions

**Option A — Embrace strict semantics (recommended)**

Formally adopt the interpretation: 0 = confirmed zero enrollment (positive fact), NULL = not yet verified (missing data). Reject any value other than 0 or NULL at ingest. Update 11-cross-validation to match xlsx wording (or flag the xlsx as needing correction to "must = 0"). Explicitly document the semantic difference in the data contract so analytics queries use the correct interpretation.

> Pros: Eliminates silent data corruption, makes NULL vs 0 semantically meaningful, aligns with the stricter 11-series tradition. Cons: Requires updating 11-cross-validation or correcting the xlsx upstream.

**Option B — Follow xlsx weak constraint literally**

Accept the xlsx wording as authoritative: E1=3 implies E2 "should be" 0 or NULL, meaning NULL is permitted. Treat NULL as a valid soft state representing "not applicable / not eligible" rather than "unknown". Update downstream code expectations to handle NULL gracefully.

> Pros: Matches the literal xlsx text, no upstream correction needed. Cons: Loses the semantic distinction between "unknown" and "confirmed zero", risks analytics misinterpretation.

**Option C — Escalate to PM/RA for a binding decision**

Neither team can resolve this unilaterally. Request PM/RA to confirm the canonical semantics of NULL vs 0 for E2 and issue a binding ruling. All documents (xlsx, 11-series, data contract) will then be updated to match.

> Pros: Single authoritative decision, future-proof. Cons: Blocks implementation until PM/RA responds.

## 问题（中文）

E2（留学生人数）是留学生实际招生人数的计数字段。E1（是否招留学生）是招生资质状态标志：1 = 可招生，2 = 有条件招生，3 = 不可招生。

两份权威文档对 E1=3 时 E2 的约束措辞给出了相互矛盾的表述：

| 文档 | 措辞 | 约束强度 |
|---|---|---|
| xlsx Cross-Validation 列 | "should be 0 or NULL" | 弱约束 — "should"，允许 NULL |
| 11-cross-validation（历史版本） | "must = 0" | 强约束 — "must"，拒绝 NULL |

"should"与"must"的措辞差异，以及 NULL 与 0 的处理方式均未解决。更重要的是，NULL 和 0 携带不同的业务语义：NULL 表示尚未核实（数据未采集），0 表示确认零招生（学校确实没有符合条件的留学生项目，是正向断言）。将两者混用会在实际上"未知"时产生错误的"已知零"记录。

如果摄入校验层遵循弱约束（xlsx），而下游代码期望严格零值，则会产生静默不匹配并破坏分析准确性。数据团队和开发团队各自引用不同文档，导致对实现的假设相互对立。

## 推荐方案（中文）

**方案 A — 采用严格语义（推荐）**

正式采用如下解释：0 = 确认零招生（正向事实），NULL = 尚未核实（数据缺失）。在摄入层拒绝 0 和 NULL 以外的值。将 11-cross-validation 更新为与 xlsx 一致（或将 xlsx 标记为需要修正为 "must = 0"）。在数据契约中明确文档化语义差异，供分析查询正确使用。

> 优点：消除静默数据损坏，使 NULL vs 0 具有语义意义，与更严格的 11-series 传统对齐。缺点：需要更新 11-cross-validation 或修正上游 xlsx。

**方案 B — 严格按 xlsx 弱约束执行**

以 xlsx 措辞为权威：E1=3 时 E2 "should be" 0 or NULL，即允许 NULL。将 NULL 视为有效的软状态（"不适用/不符合资质"），而非"未知"。更新下游代码期望以优雅处理 NULL。

> 优点：与 xlsx 字面文本一致，无需上游修正。缺点：失去"未知"与"确认零"之间的语义区分，存在分析误读风险。

**方案 C — 升级给 PM/RA 做最终决策**

任何一方都无法单方面解决此问题。请求 PM/RA 确认 NULL vs 0 对 E2 的规范语义并做出有约束力的裁决。之后所有文档（xlsx、11-series、数据契约）将统一更新以匹配该决策。

> 优点：单一权威决策，具有长期有效性。缺点：在 PM/RA 回应之前阻塞实现。

## Glossary

> **silent mismatch**: 静默不匹配——无声的数据不一致，上下游期望不同时不会报错，但数据已损坏
> **business semantics**: 业务语义——数据在业务上的含义，即"这条数据代表什么"
> **weak constraint**: 弱约束——使用"should"，允许一定灵活性（如接受 NULL）
> **strong constraint**: 强约束——使用"must"，严格要求，不允许灵活性

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| silent mismatch | 静默不匹配（无声的数据不一致） | silent mismatch |
| business semantics | 业务语义（数据在业务上的含义） | business semantics |
| weak constraint | 弱约束（使用"should"，允许 NULL） | weak constraint |
| strong constraint | 强约束（使用"must"，拒绝 NULL） | strong constraint |
| Cross-Validation | 交叉验证规则 | Cross-Validation |
| E1 | 是否招留学生（留学生招生资质状态） | International Student Enrollment Status |
| E2 | 留学生人数（留学生实际招生计数） | International Student Count |
