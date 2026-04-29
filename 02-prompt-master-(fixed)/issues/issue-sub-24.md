# B0 Prompt Column XLSX vs Cross-Validation Mismatch

## Problem

The xlsx source for B0 (Quality Rating) has a Prompt column that references `B1-B4` as its source fields, but the Cross-Validation column for the same field references `B1, B4, B5`. This inconsistency means the LLM extraction prompt would be pulling from a different set of source fields than what the cross-validation rule expects. Both columns are authoritative xlsx cells — there is no way to determine which is the intended set without external confirmation. The downstream consequence is that any college's B0 star rating could be computed from a different formula than what validation checks against.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 12 | B0 | Quality Rating | 综合质量等级 |
| 13 | B1 | National "Double High" Status | 双高计划 |
| 14 | B4 | Provincial Recognition | 省级示范/骨干 |
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 |

**Option A — Confirm via PM/RA that B1, B4, B5 is correct, update xlsx Prompt column**
Ask PM/RA to confirm the authoritative source field set for B0. If `B1, B4, B5` is correct, data team corrects the Prompt column in xlsx from `B1-B4` to `B1, B4, B5`. After correction, re-run `compare_xlsx_to_md.py` to confirm 0 mismatches. Pros: resolves the inconsistency at the source, enables automated SSOT validation. Cons: requires PM/RA input before action.

**Option B — Confirm via PM/RA that B1-B4 is correct, update Cross-Validation column**
If `B1-B4` (i.e., B1 and B4 only, excluding B5) is the intended formula, then the Cross-Validation column in xlsx must be updated to match. Data team makes the change upstream. Pros: fixes the mismatch at the validation side. Cons: same dependency on PM/RA decision.

**Option C — Treat B0 as temporarily unimplementable, defer to later PM decision**
Leave both xlsx cells as-is and flag B0 as Tier 1 but blocked. Do not generate a field file for B0 until the formula is confirmed. Pros: avoids incorrect implementation. Cons: B0 remains unimplementable for the current batch, blocks any downstream logic that depends on star rating.

## 问题（中文）

B0（综合质量等级）的 xlsx 源文件中，Prompt 列引用了 `B1-B4` 作为派生字段，但同一行的 Cross-Validation 列引用的是 `B1, B4, B5`。这一不一致意味着：LLM 抽取提示词所依据的字段集合与交叉验证规则所依据的字段集合不同。两个都是权威 xlsx 单元格，无法单方面判断哪个是正确版本，需要外部确认。否则任何院校的 B0 星评级都可能与验证规则所期望的公式不一致。

## 推荐方案（中文）

**方案 A — 确认 B1, B4, B5 为正确公式，修改 xlsx Prompt 列**
向 PM/RA 确认 B0 的权威派生字段集合。如果确认 `B1, B4, B5` 正确，则由数据团队将 xlsx 的 Prompt 列从 `B1-B4` 改为 `B1, B4, B5`。更正后重新运行 `compare_xlsx_to_md.py` 确认 0 不匹配。优点：在源头上解决不一致，支持自动化 SSOT 校验；缺点：需要等 PM/RA 决策。

**方案 B — 确认 B1-B4（含 B5）为正确公式，修改 Cross-Validation 列**
如果确认引用的字段集合应为 `B1-B4`（即只取 B1 和 B4，不含 B5），则数据团队将 Cross-Validation 列更正为 `B1-B4`，与 Prompt 列保持一致。优点：在验证侧修复不一致；缺点：同样依赖 PM/RA 决策。

**方案 C — B0 暂标记为不可实现，等待 PM 最终确认**
暂不修改 xlsx 两列内容，将 B0 标记为 Tier 1 但暂时阻塞，本批次不生成 B0 字段文件，直至公式确认完毕。优点：避免错误实现；缺点：B0 在本期无法落地，可能阻塞依赖星级评分的下游逻辑。

## Glossary

> **drift**: 漂移（派生文件逐渐与源文件不一致）
> **mismatch**: 不匹配（两个对应源之间的内容差异）
> **orphan file**: 孤儿文件（存在但无任何索引引用的文件）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| drift | 漂移（派生文件逐渐与源文件不一致） | drift |
| mismatch | 不匹配（两个对应源之间的内容差异） | mismatch |
| orphan file | 孤儿文件（存在但无任何索引引用的文件） | orphan file |
| SSOT | 单一权威源 | Single Source of Truth |
| re-run | 重新运行 | re-run |
| Cross-Validation | 交叉验证（字段间一致性校验规则） | Cross-Validation |
