# 50 vs 42 Cross-Validation Rules — Unexplained 8-Rule Gap

## Problem

The 11-series (`11-cross-validation/`) historically describes 50 cross-validation rules, but the source xlsx `Cross-Validation` column contains only 42 explicit rule texts. When a developer reads a single field md in the 02 series, there is no indication of which cross-validation rules constrain that field — the field mds have near-zero back-references to the 11-series. This creates two problems: (1) the 8 extra rules in 11 that have no xlsx source row may be derived, inferred, or deprecated rules that were never cleaned up, making their status ambiguous; (2) maintainers cannot discover which of the 50 (or 42) rules apply to a given field without reading all 11 documents top-to-bottom, which is not machine-readable and does not scale.

## Recommended Solutions

**Option A — Reconcile the count gap first, then add back-references to field mds**

Run a script to enumerate all cross-validation rule texts from the xlsx column (expect 42) and compare against the 50 rules cited in the 11-series main file. Identify the 8 rules present in 11 but absent from xlsx: if they are derived rules, add them explicitly to the xlsx with an origin note; if they are deprecated, remove them from 11. After reconciliation, add "Cross-Validation: see 11-cross-validation rule N" inline references to every affected field md — at minimum all fields that have a Cross-Validation entry in the xlsx.

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 1 | A1 | College Name (English) | 英文校名 |
| 2 | A2 | College Name (Chinese) | 中文校名 |
| 12 | B0 | Quality Rating | 综合质量等级 |
| 16 | C1 | Total Programs Offered | 招生专业数 |

> Pro: resolves the structural inconsistency at its root, making both sources authoritative and automatable. Con: requires manual rule-by-rule audit of all 50 entries before any automation can proceed.

**Option B — Add cross-validation back-reference density check to field mds without reconciling the gap**

Accept the 50/42 discrepancy as a known historical artifact for now. Focus effort on adding machine-readable cross-validation rule pointers to field mds: for each field that has a rule in the xlsx column, insert a line "Cross-Validation: 11-cross-validation rule N" in the field md. Run the check script (`compare_xlsx_to_md.py`) to flag any field md that has a Cross-Validation entry in xlsx but no back-reference.

> Pro: gives developers immediate discoverability without requiring a full rule audit. Con: the 8-rule gap remains unexplained; any future automation that reads only the xlsx column will still miss 8 rules that only exist in 11.

**Option C — Deprecate the 11-series main file, move all rules into xlsx as the sole SSOT**

Treat the xlsx `Cross-Validation` column as the only authoritative source. Audit the 8 extra rules in 11: those that are valid should be added to the xlsx; those that are inferential or deprecated should be documented and removed. After the xlsx is the sole source, build a parser that generates human-readable rule indexes per field automatically from the xlsx column, eliminating the need for manual back-references in field mds.

> Pro: eliminates the two-sources problem permanently and enables full automation. Con: most work upfront — requires full 50-rule audit and possible xlsx modification (through data-team上游, not directly).

## 问题（中文）

11-series（`11-cross-validation/`）历史文档引用了 50 条交叉验证规则，但源 xlsx 的 `Cross-Validation` 列只包含 42 条明确的规则文本。同时，02 系列的字段文件（field mds）对 11-series 规则的反向引用密度几乎为零。问题由此产生两层影响：（1）11 中存在但 xlsx 中没有源行的 8 条额外规则，其状态不明确——是推导规则、推断约束还是从未清理的已弃用规则，无从判断；（2）维护者无法以机器可读的方式发现某一字段受哪些交叉验证规则约束，必须从头到尾读完 11 份文档才能确定，这不可扩展且容易遗漏。

## 推荐方案（中文）

**方案 A — 先调和计数差距，再在字段文件中添加反向引用**

运行脚本枚举 xlsx 列中的所有交叉验证规则文本（预期 42 条），与 11-series 主文件引用的 50 条逐条对比。识别出存在于 11 但缺失于 xlsx 的 8 条规则：如果是推导规则，在 xlsx 中补充并注明来源；如果是已弃用规则，从 11 中移除。调和完成后，在每条受影响字段文件的对应位置插入内联引用 "Cross-Validation: see 11-cross-validation rule N"，至少覆盖所有在 xlsx 列中有交叉验证条目的字段。

> 优点：从根本上解决结构不一致问题，使两个来源都可自动化追溯。缺点：在任何自动化可行之前，需要先进行逐规则的Manual审计。

**方案 B — 在不调和差距的前提下，提高字段 md 的交叉验证反向引用密度**

先将 50/42 的计数差异作为已知的历史遗留问题搁置。将工作重心放在为字段文件添加机器可读的交叉验证规则指针上：对 xlsx 列中有规则的每条字段，在字段 md 中插入一行 "Cross-Validation: 11-cross-validation rule N"。运行检查脚本（`compare_xlsx_to_md.py`），对 xlsx 有交叉验证条目但无反向引用的字段 md 进行标注。

> 优点：让开发者立即获得可发现性，无需进行完整规则审计。缺点：8 条规则差距仍未解释；未来任何只读 xlsx 列的自动化仍然会遗漏那 8 条仅存在于 11 中的规则。

**方案 C — 废弃 11-series 主文件，将所有规则迁入 xlsx 作为唯一 SSOT**

将 xlsx 的 `Cross-Validation` 列作为唯一权威来源。对 11 中的 8 条额外规则进行审计：有效的规则补充到 xlsx；推断性或已弃用的规则记录后移除。待 xlsx 成为唯一来源后，构建一个解析器从 xlsx 列自动生成每字段的人类可读规则索引，消除在字段 md 中Manual反向引用的需求。

> 优点：永久消除双来源问题，实现全自动化。缺点： upfront 工作量最大——需要完整审计 50 条规则，并可能需要修改 xlsx（需通过数据团队上游，而非直接修改）。

---

## Glossary

> **back-reference density**: 反向引用密度（单个字段 md 中提及 11-series 交叉验证规则的频次）
> **cross-validation rule**: 交叉验证规则（入库前检查多个字段之间一致性的自动化规则）
> **deprecated rule**: 已弃用规则（不再使用但未从文档中移除的规则）
> **derived rule**: 推导规则（从其他规则或业务逻辑推导出来的规则，非直抽）
> **field md**: 字段文件（data-spec 目录下 field-{seq}-{fid}.md 单字段详细规范）
> **inferiential rule**: 推断规则（根据字段关系推断存在但未被显式定义的规则）
> **machine-readable**: 机器可读（可由程序自动处理/解析）
> **rule count discrepancy**: 规则计数差异（50 vs 42 的统计不一致）
> **silent ignored**: 静默忽略（规则存在但不生效，且无提示）
> **SSOT**: 单一权威数据源（Single Source of Truth）
> **structurally inconsistent**: 结构不一致（两个权威来源在计数/覆盖范围上不对等）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| back-reference density | 反向引用密度 | back-reference density |
| cross-validation rule | 交叉验证规则 | cross-validation rule |
| deprecated rule | 已弃用规则 | deprecated rule |
| derived rule | 推导规则 | derived rule |
| field md | 字段文件 | field md |
| inferiential rule | 推断规则 | inferiential rule |
| machine-readable | 机器可读 | machine-readable |
| rule count discrepancy | 规则计数差异 | rule count discrepancy |
| silent ignored | 静默忽略 | silent ignored |
| SSOT | 单一权威数据源 | Single Source of Truth |
| structurally inconsistent | 结构不一致 | structurally inconsistent |
