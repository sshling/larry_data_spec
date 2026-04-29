# J6 — Lone J-Fees Field Stranded in 02 xlsx

## Problem

J6 (Regional Cost Level) is the sole J-Fees field embedded in `02_Prompt Master.xlsx`, while all 8 other J-series fields (J2a, J2b, J3, J7a, J7b, J8, J9, J9m) live in `04_Fees Extraction.xlsx`. The 02 xlsx lacks a `── J-Fees ──` separator row, so J6 appears without any section context — it is structurally invisible to anyone scanning the J-Fees section in 04. The field-index correctly records J6's location as "02 xlsx row 122" and the other 8 as "04", but the organizational reason for the split is undocumented.

## Recommended Solutions

**Option A — Confirm with data team, migrate J6 into 04 xlsx**

Ask the data team to move J6 from `02_Prompt Master.xlsx` into `04_Fees Extraction.xlsx` alongside the other 8 J fields, and add a `── J-Fees ──` separator row in 02 to maintain structural parity. This resolves the organizational anomaly and makes J-Fees management self-contained in one file.

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 093 | J6 | Regional Cost Level | 区域费用水平 |

> Pros: clean separation, all J-Fees fields in one file, no future confusion. Cons: requires data team to modify their xlsx source.

**Option B — Confirm with data team, add J-Fees separator in 02 xlsx only**

Ask the data team to add a `── J-Fees ──` separator row in `02_Prompt Master.xlsx` at row 122, keeping J6 in place. This acknowledges the split as intentional while improving structural visibility.

> Pros: minimal change, clarifies intent without moving data. Cons: leaves J6 isolated in a different file from its J-Fees siblings, which may still confuse downstream editors.

**Option C — Leave as-is, document the anomaly**

Retain the current split and add a note in both field-index.md and the J6 field file explaining that J6 belongs to the J-Fees group but is intentionally placed in 02 for a reason known to the data team.

> Pros: no xlsx changes needed. Cons: the anomaly remains, and future maintainers may still miss J6 when editing J-Fees logic.

## 问题（中文）

J6（区域费用水平）是唯一一个嵌入 `02_Prompt Master.xlsx` 的 J 系列费用字段，而其他 8 个 J 字段（J2a、J2b、J3、J7a、J7b、J8、J9、J9m）全部位于 `04_Fees Extraction.xlsx`。02 xlsx 中没有 `── J-Fees ──` 分节标记行，导致 J6 在没有任何上下文的情况下单独出现——对于在 04 中扫描 J-Fees 分节的人来说，J6 在结构上是"隐形"的。field-index.md 正确记录了 J6 的位置是"02 xlsx 第 122 行"，其他 8 个字段是"04"，但这种拆分的组织原因未留下任何说明。

## 推荐方案（中文）

**方案 A — 确认后由数据团队将 J6 迁移至 04 xlsx**

请数据团队将 J6 从 `02_Prompt Master.xlsx` 移至 `04_Fees Extraction.xlsx`（与其他 8 个 J 字段同在），并在 02 中补充 `── J-Fees ──` 分节标记行以保持结构对等。这样可以将所有 J-Fees 字段统一管理，消除组织异常。

> 优点：职责边界清晰，所有 J-Fees 字段在同一文件，后续维护不遗漏。缺点：需要数据团队修改上游 xlsx。

**方案 B — 确认后在 02 xlsx 中仅添加 J-Fees 分节标记**

请数据团队在 `02_Prompt Master.xlsx` 第 122 行添加 `── J-Fees ──` 分节标记，保留 J6 在原位置。这表示拆分是有意为之，同时改善结构可见性。

> 优点：最小改动，明确意图而不移动数据。缺点：J6 仍与其他 J-Fees 字段分属不同文件，下游编辑者可能产生困惑。

**方案 C — 维持现状，在文档中标注该异常**

保持当前拆分，在 field-index.md 和 J6 字段文件中添加注释，说明 J6 属于 J-Fees 组但有意放在 02 中（具体原因只有数据团队知道）。

> 优点：无需修改 xlsx。缺点：异常持续存在，未来维护者编辑 J-Fees 逻辑时仍可能遗漏 J6。

---

## Glossary

> **incommensurable**: 量纲不可通约的（不同性质的指标无法直接比较或合并）
> **structural anomaly**: 结构异常（与既定分类体系不一致的放置方式）
> **separator row**: 分节标记行（用于在 xlsx 中区分不同字段组的可见分隔符）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
| --- | --- | --- |
| incommensurable | 量纲不可通约的（不同性质的指标无法直接比较或合并） | incommensurable |
| structural anomaly | 结构异常（与既定分类体系不一致的放置方式） | structural anomaly |
| separator row | 分节标记行（用于在 xlsx 中区分不同字段组的可见分隔符） | separator row |
| stranded | 搁浅的（落在异常位置的） | stranded |
| organizational anomaly | 组织异常（跨文件分布导致的管理混乱） | organizational anomaly |
| ownership question | 归属问题（由谁负责、谁有权限修改的问题） | ownership question |
