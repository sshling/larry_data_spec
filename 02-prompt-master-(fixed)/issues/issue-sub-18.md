# D2 Tier=NULL Triggers False Violations in C6 Cross-Validation

## Problem

C6 (Study & Internship Model, Tier 1) carries a cross-validation rule: when C6 = 1 or 2, D2 must be populated (employer-sponsored classes / dingdanban should be present). The problem is that D2 itself has Tier = NULL, meaning it is scheduled for extraction last or after C6. When the validation pipeline runs C6's cross-rule before D2 has been extracted, it reads D2 = NULL, interprets NULL as "no dingdanban," and fires a false violation. D2 also has no Batch Group assignment, making its execution order completely undefined — it could run before, after, or concurrently with C6, with no guaranteed ordering relative to C6's validation.

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 20 | C6 | Study & Internship Model | 培养模式 |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 |

This is a structural race condition. No amount of pipeline optimization resolves it without an explicit ordering rule that ensures D2 is extracted before C6's validation fires.

## Recommended Solutions

**Option A — Promote D2 to Tier 2 minimum**

Assign D2 Tier 2 at minimum. A Tier 1 field's (C6) cross-validation rule depends on D2; therefore D2 must be extracted before that rule can fire correctly. Promoting D2 ensures it is scheduled in an earlier batch where it is reliably available when C6 validation runs.

- **Pros**: Eliminates the race condition at the structural level; D2 gets extracted before any dependent Tier 1 validation.
- **Cons**: Requires PM/RA confirmation that D2's extraction priority should rise; Tier migration may affect overall batch scheduling.

> The cross-validation dependency on a Tier 1 field is the strongest signal that D2 cannot remain Tier = NULL.

**Option B — Conditional skip in IngestCollegeRequest validation**

In `IngestCollegeRequest`, skip the D2-dependent portion of C6's cross-validation rule when D2 = NULL, treating it as "pending D2 extraction" rather than a violation. The check would fire again after D2 is populated (e.g., via a second-pass or re-validation step).

- **Pros**: No tier changes required; preserves current scheduling; false violations disappear once D2 is extracted.
- **Cons**: Adds conditional logic to validation layer; "pending" state may confuse manual reviewers who see the rule deferred rather than satisfied.

**Option C — Add explicit ordering constraint to batch scheduling**

Introduce a scheduling rule: "fields referenced by cross-validation rules must be extracted before the fields that reference them." Apply this globally so D2 (referenced by C6) is guaranteed to extract before C6's validation fires.

- **Pros**: Systematic fix that prevents all similar race conditions across all fields; future-proof.
- **Cons**: Increases scheduling complexity; requires a data-team-side policy change and enforcement mechanism.

## 问题（中文）

C6（培养模式，Tier 1）有一条交叉验证规则：当 C6 = 1 或 2 时，D2（订单班/冠名班）必须有值（应存在校企合作订单班）。问题在于 D2 自身的 Tier = NULL，意味着它的提取顺序被安排在最后或晚于 C6。当验证管线的调度在 D2 提取之前执行 C6 的交叉验证时，D2 尚为 NULL，系统将 NULL 解读为"无订单班"，触发误报。此外，D2 没有任何 Batch Group 指定，其执行顺序完全不确定——可能在 C6 之前、之后或与之并发执行。

这是一个结构性的竞态条件。不建立明确的排序规则，无论如何优化管线都无法解决。

## 推荐方案（中文）

**方案 A — 将 D2 升级为最低 Tier 2**

将 D2 的 Tier 至少提升至 2。Tier 1 字段 C6 的交叉验证规则依赖 D2，因此 D2 必须先于该规则执行。提升 D2 的 Tier 可确保它被安排在较早批次提取，在 C6 验证执行时已可获得 D2 的值。

- **优点**：从结构层面消除竞态条件；D2 在任何依赖它的 Tier 1 验证之前完成提取。
- **缺点**：需要 PM/RA 确认 D2 的提取优先级调整；Tier 变更可能影响整体批次调度。

> C6 对 D2 的交叉验证依赖是 D2 不能继续维持 Tier = NULL 的最强信号。

**方案 B — 在 IngestCollegeRequest 验证中条件跳过**

在 `IngestCollegeRequest` 中，当 D2 = NULL 时，跳过 C6 交叉验证规则中依赖 D2 的部分，将其视为"等待 D2 提取"状态而非违规。后续在 D2 提取完成后再触发二次验证（如通过第二轮校验）。

- **优点**：无需修改 Tier；保留当前调度逻辑；D2 提取完成后误报自然消除。
- **缺点**：验证层引入条件分支逻辑；"待提取"状态可能让审核人员困惑，不知道规则是被延迟还是已满足。

**方案 C — 在批次调度中加入显式排序约束**

引入调度规则："被交叉验证规则引用的字段必须在引用它的字段之前提取。"将此规则全局化，确保 D2（在 C6 之前被引用）在 C6 的验证执行前完成提取。

- **优点**：系统性修复，可防止未来出现类似竞态条件。
- **缺点**：增加调度复杂性；需要数据团队侧建立政策并配套执行机制。

---

## Glossary

> **race condition**: 竞态条件（执行顺序不确定导致的结果不确定性）
> **false violation**: 误报（由时序问题引起、而非真实数据错误的违规标记）
> **timing artifact**: 时序产物（由执行顺序导致的人为现象）
> **pollute**: 污染（用虚假数据干扰正常数据）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| race condition | 竞态条件（执行顺序不确定导致的结果不确定性） | race condition |
| false violation | 误报（由时序问题引起、而非真实数据错误的违规标记） | false violation |
| timing artifact | 时序产物（由执行顺序导致的人为现象） | timing artifact |
| structural race condition | 结构性竞态条件 | structural race condition |
| ordering rule | 排序规则 | ordering rule |
| pending D2 extraction | 等待 D2 提取（D2 尚未提取的状态） | pending D2 extraction |
| Cross-Validation | 交叉验证规则 | Cross-Validation |
| pollute | 污染（用虚假数据干扰正常数据） | pollute |
