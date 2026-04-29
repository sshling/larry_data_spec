# N2 Data Sources — Computed Field With No Formula Defined

## Problem

N2 (Data Sources) is a COMPUTED field (seq 106, row 117) with no Prompt, no Validation Rule, no Fallback, and no Tier assignment — making it the only N-series metadata field that is completely undefined. The field is intended to track which data sources contributed to a college's profile, but the xlsx provides zero implementation guidance: no formula, no output format, no examples. Without a defined computation rule, N2 will silently produce NULL at runtime, providing no data provenance annotation to downstream consumers.

| seq | Field ID | EN Label | ZH Label | Tier | Source |
|---|---|---|---|---|---|
| 106 | N2 | Data Sources | 数据来源 | NULL | COMPUTED |

## Recommended Solutions

**Option A — Define N2 as a source-label list, document in 09-backend-fields**

Confirm with the data team that N2's runtime value is a comma-separated list of active source types for this college: `MOE` / `DATABASE` for authoritative fields, `LLM` for extracted fields, `SCRAPE` for web-fetched fields, `MANUAL` for human-entered fields. Document the derivation formula in `09-backend-fields/backend-fields.md` and add a cross-reference in `field-106-n2.md`. Assign Tier 2 so it participates in extraction scheduling.

- Pros: Full data provenance visibility for consumers; single source of truth in 09; Tier assignment enables scheduling.
- Cons: Requires data team sign-off on semantics; downstream consumers may need schema migration if they expect a different format (e.g., bitmask).

**Option B — Define N2 as a bitmask of active source types**

Treat N2 as a compact bitmask integer where each bit represents an active source category (bit 0 = DATABASE, bit 1 = LLM, bit 2 = SCRAPE, bit 3 = MANUAL). Document the bit positions in `09-backend-fields/backend-fields.md` and add the mask values to `field-106-n2.md`. Assign Tier 2.

- Pros: Space-efficient; easy for code to test source presence at runtime.
- Cons: Not human-readable without a lookup table; requires data team to compute bit positions for each college; less intuitive for downstream consumers expecting a label list.

**Option C — Defer N2, assign Tier NULL, document as blocked**

Keep N2's current state (no Prompt, no formula, Tier = NULL) and explicitly mark it as blocked pending PM/RA decision on output format. Document the blocker in `field-106-n2.md` with a note that it will not be scheduled for extraction until semantics are confirmed.

- Pros: No rework if the data team changes its mind on semantics.
- Cons: N2 remains non-functional; downstream provenance use cases are unblocked; blocks any pipeline that depends on N2 values.

---

## 问题（中文）

N2（数据来源）是一个 COMPUTED 字段（序号 106，行 117），但它没有任何 Prompt、没有验证规则、没有 Fallback 值、Tier 也为 NULL——是 N 系列元数据字段中唯一一个完全未定义的字段。该字段本意是标注本条院校数据使用了哪些来源（MOE/DATABASE/LLM/SCRAPE/MANUAL），但 xlsx 中没有任何实现指引：没有公式、没有输出格式、没有示例。**没有计算规则，N2 在运行时将静默返回 NULL**，无法为下游消费者提供数据溯源能力。

## 推荐方案（中文）

**方案 A — 定义 N2 为来源标签列表，在 09-backend-fields 中记录**

与数据团队确认：N2 的运行时值是本院校活跃来源类型的逗号分隔列表（如 `DATABASE,LLM,SCRAPE`）。在 `09-backend-fields/backend-fields.md` 中记录该派生规则，在 `field-106-n2.md` 中添加交叉引用。将 N2 分配 Tier 2，纳入提取调度。

- 优点：下游消费者可完整看到数据溯源；公式统一记录在 09；Tier 分配后进入调度流程。
- 缺点：需要数据团队确认语义；若下游预期格式不同（如位掩码）则需做 schema 迁移。

**方案 B — 定义 N2 为来源类型位掩码**

将 N2 设计为紧凑的位掩码整数，每位代表一种来源类别（bit 0 = DATABASE，bit 1 = LLM，bit 2 = SCRAPE，bit 3 = MANUAL）。在 `09-backend-fields/backend-fields.md` 记录各位含义，在 `field-106-n2.md` 记录掩码值。将 N2 分配 Tier 2。

- 优点：存储空间小；代码判断某来源是否存在时效率高。
- 缺点：人类不可读（需查表）；数据团队需为每所院校计算位掩码值；下游若期望标签列表则不匹配。

**方案 C — 暂缓 N2，保持 Tier NULL，标记为 blocked**

维持 N2 当前状态（无 Prompt、无公式、Tier = NULL），在 `field-106-n2.md` 中注明"等待 PM/RA 确认输出格式后实施"，暂不纳入调度。

- 优点：数据团队语义未确定时避免返工。
- 缺点：N2 持续无功能；依赖 N2 的下游溯源场景无法推进；阻塞任何依赖 N2 的管道。

---

## Glossary

> **data provenance**: 数据溯源（数据的来源和转换历史记录）
> **bitmask**: 位掩码（使用位位置表示多个布尔状态的紧凑格式）
> **runtime NULL**: 运行时 NULL（字段在提取时无输出且不引发错误）
> **ambiguous semantics**: 模糊语义（输出含义不明确）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| data provenance | 数据溯源（数据的来源和转换历史记录） | data provenance |
| bitmask | 位掩码（使用位位置表示多个布尔状态的紧凑格式） | bitmask |
| runtime NULL | 运行时 NULL（字段在提取时无输出且不引发错误） | runtime NULL |
| ambiguous semantics | 模糊语义（输出含义不明确） | ambiguous semantics |
| COMPUTED | 计算字段（由其他字段派生，非 LLM 直抽） | COMPUTED |
| source labels | 来源标签（MOE/DATABASE/LLM/SCRAPE/MANUAL 等来源类型标识） | source labels |
| active source types | 活跃来源类型（当前院校正在使用的全部数据来源类别） | active source types |
