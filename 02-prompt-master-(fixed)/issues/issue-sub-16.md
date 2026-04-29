# A2/A4/G1 — DATABASE Fields: moe:sync Unimplemented, Ingest Behavior Undefined

## Problem

A2, A4, and G1 are three DATABASE-source fields whose authoritative values should be synced from the Ministry of Education (MOE) public dataset, not extracted by LLM. The current implementation status of `php artisan moe:sync` — the command meant to pull these values — is unknown. Separately, the ingest API behavior when a POST payload contains A2, A4, or G1 is also undefined: the system has not specified whether such values are overwritten, silently ignored, or outright rejected.

The three fields are:

- **A2**: College Name (Chinese) — primary identity anchor
- **A4**: National Institution Code — 8-digit MOE government identifier
- **G1**: Province — normalization anchor for 7+ downstream location fields

If both the sync process and the data-team ingest API write to these fields, a last-write-wins race condition could corrupt college identity. If the ingest API silently ignores incoming A2/A4/G1 values, data teams could inject fake MOE codes without detection — a security boundary failure. And if A4 or G1 is wrong, that incorrect value propagates to 7+ downstream fields.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 2 | A2 | College Name (Chinese) | 中文校名 |
| 3 | A4 | National Institution Code | 院校代码 |
| 55 | G1 | Province | 省/直辖市 |

**Option A — Implement moe:sync as scheduled sync, reject ingest writes to A2/A4/G1 (Preferred)**
Implement `php artisan moe:sync` as a schedule-based command that populates A2, A4, and G1 before LLM extraction runs for each college. Immediately add A2/A4/G1 to the ingest API field whitelist — only `moe:sync` can write these three fields; any POST payload from the data team containing them is rejected with a 422 error. Document the sync architecture in `09-backend-fields` and explicitly declare the overwrite/ignore/reject behavior for A2/A4/G1 in `summary-data-contract.md`.
> Pros: clear ownership (sync owns these fields), prevents race conditions, blocks fake MOE code injection. Cons: requires implementation work before data intake can proceed.

**Option B — Defer moe:sync, implement ingest whitelist immediately**
If the sync command cannot be built in the current sprint, immediately add the field whitelist so the ingest API rejects any POST containing A2, A4, or G1. This preserves the security boundary even if the sync is delayed. Document the deferred sync plan and the reason for the deferral.
> Pros: prevents security boundary failure in the interim. Cons: A2/A4/G1 remain empty until sync is built, blocking any downstream that depends on these fields.

**Option C — Allow ingest to overwrite, document race condition risk**
Allow the ingest API to accept and overwrite A2/A4/G1 values from POST payloads, and explicitly document that teams using `moe:sync` and the ingest API concurrently do so at their own risk of last-write-wins corruption.
> Pros: maximum flexibility for data teams in the short term. Cons: A2 is the primary identity key — race condition here is a data integrity critical issue; also violates the DATABASE field ownership principle.

## 问题（中文）

A2、A4、G1 是三个来源类型为 DATABASE 的字段，其权威值应从教育部（MOE）公开数据集同步，而非由 LLM 抽取。目前用于拉取这些值的 `php artisan moe:sync` 命令实现状态未知。更进一步，当摄入 API（ingest API）收到包含 A2、A4 或 G1 的 POST 请求时，系统也未定义其处理策略——是覆盖（overwrite）、静默忽略（ignore）还是直接拒绝（reject）。

三个字段分别是：

- **A2**：中文校名 — 院校身份的主要锚点
- **A4**：院校代码 — 8 位教育部政府编号
- **G1**：省/直辖市 — 7 个以上下游位置字段的标准化锚点

若同步过程和数据团队的摄入 API 同时写入这些字段，"后写者胜"（last-write-wins）的竞态条件会破坏院校身份。若摄入 API 静默忽略传入的 A2/A4/G1，则数据团队可在无检测的情况下注入伪造的 MOE 代码——这是安全边界的失效。而 A4 或 G1 若出错，该错误会扩散至 7 个以上的下游字段。

## 推荐方案（中文）

| 序号 | 字段 ID | 英文名 | 中文名 |
| --- | ------- | ------ | ------ |
| 2 | A2 | College Name (Chinese) | 中文校名 |
| 3 | A4 | National Institution Code | 院校代码 |
| 55 | G1 | Province | 省/直辖市 |

**方案 A — 实现 moe:sync 定时同步，摄入时拒绝写入 A2/A4/G1（推荐）**
实现 `php artisan moe:sync` 作为基于调度周期的命令，在每所院校运行 LLM 提取之前先填充 A2、A4、G1。立即在摄入 API 中添加 A2/A4/G1 字段白名单——只有 `moe:sync` 可以写入这三个字段；数据团队的任何包含这些字段的 POST 请求均返回 422 拒绝。将同步架构记录在 `09-backend-fields`，并在 `summary-data-contract.md` 中明确声明 A2/A4/G1 的覆盖/忽略/拒绝行为。
> 优点：明确归属（同步进程拥有这些字段）、防止竞态条件、阻止伪造 MOE 代码注入。缺点：在数据摄入推进前需要完成实现工作。

**方案 B — 暂缓 moe:sync，立即实现摄入字段白名单**
若同步命令无法在当前 sprint 完成，立即添加字段白名单，使摄入 API 拒绝任何包含 A2、A4 或 G1 的 POST。虽同步推迟，但此措施仍可保全安全边界。记录推迟原因和同步计划。
> 优点：在过渡期内防止安全边界失效。缺点：A2/A4/G1 在同步实现前保持空值，阻塞依赖这些字段的下游逻辑。

**方案 C — 允许摄入覆盖，明确记录竞态条件风险**
允许摄入 API 接受并覆盖 POST 中传来的 A2/A4/G1 值，并明确告知并用 `moe:sync` 和摄入 API 并发的团队存在后写者胜数据损坏风险。
> 优点：短期内对数据团队最大灵活度。缺点：A2 是主要身份键——此处的竞态条件是数据完整性关键问题；同时违反 DATABASE 字段所有权原则。

---

## Glossary

> **race condition**: 竞态条件（两个并发操作争夺同一资源，最终结果取决于最后一个写入）
> **normalization anchor**: 标准化锚点（下游多个字段依赖此字段进行规范统一）
> **security boundary failure**: 安全边界失效（安全机制未能阻止不该发生的行为）
> **field whitelist**: 字段白名单（摄入 API 只允许写入的白名单内字段，拒绝白名单外字段）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
| --- | --- | --- |
| race condition | 竞态条件（两个并发操作争夺同一资源，最终结果取决于最后一个写入） | race condition |
| normalization anchor | 标准化锚点（下游多个字段依赖此字段进行规范统一） | normalization anchor |
| security boundary failure | 安全边界失效（安全机制未能阻止不该发生的行为） | security boundary failure |
| field whitelist | 字段白名单（摄入 API 只允许写入的白名单内字段，拒绝白名单外字段） | field whitelist |
| DATABASE | 数据库同步字段（来源为外部数据库同步，非 LLM 抽取） | DATABASE |
| moe:sync | 教育部数据同步命令（从 MOE 数据集同步 A2/A4/G1 的 Artisan 命令） | moe:sync |
| ingest API | 摄入 API（接收数据团队 POST 数据的接口端点） | ingest API |
| overwrite / ignore / reject | 覆盖/忽略/拒绝（三种数据处理策略） | overwrite / ignore / reject |
