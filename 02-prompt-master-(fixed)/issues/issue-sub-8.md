# C15 — Post-Diploma Pathway Field Placed 80 Rows Below Its C-Programs Section Header

## Problem

C15 (Post-Diploma Pathway / Zhuanben) appears at xlsx row 121, isolated between J6 and the N-series rows, placing it roughly 80 rows below its logical C-Programs section header (row 19). The C-Programs section runs continuously from row 19 to row 32 without interruption. This structural anomaly raises two possibilities: C15 was placed here as a late addition and forgotten in the wrong location, or its Section label in the xlsx should reflect its current row placement.

| seq | Field ID | EN Label | ZH Label |
|------|----------|----------|----------|
| 28 | C15 | Post-Diploma Pathway (Zhuanben) | 专升本说明 |

Source: TEMPLATE (constant value applicable to all 1,554 colleges, Tier 3).

A field that far from its section header is easy to miss during section-level reviews. A reviewer scanning the C-Programs block for missing fields will not see C15. This is not a blocking issue — the field data is valid — but it creates a maintainability risk for both data extraction and future audits.

## Recommended Solutions

**Option A — Relocate C15 back to the C-Programs section**

The data team moves C15 to an appropriate row within the C-Programs block (e.g., after C14 at row 32, or the next available slot). This restores logical grouping and makes C15 findable during section-level reviews.

- Pros: Correct structural organization; C15 now appears alongside other C fields; eliminates maintainability risk.
- Cons: Requires the data team to touch the xlsx; any downstream row-number references must be updated.

**Option B — Update C15's Section label to reflect its actual row position**

The data team updates the Section column value for C15 from "C-Programs" to something that reflects its current placement near J/N series (e.g., a new section label, or "J-Fees Adjacent"). This makes the xlsx self-consistent even if the structural grouping looks unusual.

- Pros: Self-documenting; no structural change needed; repo does not touch xlsx.
- Cons: A field labeled as C-Programs but sitting near J6 is still visually confusing; does not fix the underlying grouping anomaly.

**Option C — Leave as-is (document the anomaly)**

This repo records the anomaly in the issue file and takes no action. The xlsx is the authoritative source; the repo mirrors it faithfully. If C15's placement ever causes a downstream problem (e.g., a field-missing check script flags it), the fix can be revisited.

- Pros: Zero maintenance cost; repo stays consistent with xlsx; no risk of introducing new errors.
- Cons: The anomaly persists; future reviewers may still be confused.

## 问题（中文）

C15（Post-Diploma Pathway / 专升本路径）位于 xlsx 第 121 行，孤零零地夹在 J6 和 N 系列行之间，比其逻辑分节标题（C-Programs，标题位于第 19 行）低了 80 多行。C-Programs 分节从第 19 行到第 32 行连续运行，中途无间断。C15 的 EN Label 为 Post-Diploma Pathway，ZH Label 为 专升本说明，Source 为 TEMPLATE（适用于全部 1,554 所院校的常量值），Tier 为 3。

这引发两种可能：C15 是后期追加字段，被错误放置在 J6 附近；或者其 Section 标签应被修正以反映当前行位置。距分节标题如此之远的字段，在节级审查中极易被遗漏——审阅 C-Programs 区块是否有缺失字段的审查者不会看到 C15。这是一个低严重性问题，不阻塞任何实现，但不处理会造成维护隐患。

## 推荐方案（中文）

**方案 A — 将 C15 移回 C-Programs 分节**

数据团队将 C15 移动到 C-Programs 区块内的合适行（如接在 C14 第 32 行之后，或下一个空槽位）。这恢复了逻辑分组，使 C15 在节级审查中可见。

- 优点：结构正确；C15 现在与其他 C 字段并列；消除维护隐患。
- 缺点：需要数据团队操作 xlsx；任何下游行号引用需同步更新。

**方案 B — 更新 C15 的 Section 标签以反映实际行位置**

数据团队将 C15 的 Section 列值从 "C-Programs" 更新为反映其当前放置位置的标签（如贴近 J/N 系列的新分节名）。这使 xlsx 内部自洽，即便分组看起来不寻常。

- 优点：文档自洽；无需结构性改动；本仓库不动 xlsx。
- 缺点：标签为 C-Programs 却坐落在 J6 附近仍视觉混淆；未解决根本分组异常。

**方案 C — 维持现状（记录异常）**

本仓库在 issue 文件中记录该异常，不采取行动。xlsx 是权威源；本仓库忠实镜像。如果 C15 的位置未来导致下游问题（如字段缺失检查脚本标记它），可重新审视修复。

- 优点：零维护成本；仓库与 xlsx 保持一致；无引入新错误的风险。
- 缺点：异常持续存在；未来审查者仍可能困惑。

---

## Glossary

> **section header**: 分节标题（标记字段类别分组的起始行）
> **late addition**: 后期补充（在主要数据录入完成后新增的字段）
> **structural misplacement**: 结构错位（字段被放置在其逻辑分节之外的位置）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| section header | 分节标题（标记字段类别分组的起始行） | section header |
| late addition | 后期补充（在主要数据录入完成后新增的字段） | late addition |
| structural misplacement | 结构错位（字段被放置在其逻辑分节之外的位置） | structural misplacement |
