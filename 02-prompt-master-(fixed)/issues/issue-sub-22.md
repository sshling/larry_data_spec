# B0 Prompt Column — "B1-B4" vs "B1,B4,B5" Mismatch

## Problem

B0 (Quality Rating, a COMPUTED field) has two conflicting dependency declarations in xlsx row 15:

- **Prompt column** says `based on B1-B4`, which semantically implies a range (B1 through B4 inclusive = B1, B2, B3, B4)
- **Cross-Validation column** says `Depends on B1,B4,B5`, a comma-separated list

The problem: B2 and B3 do not exist anywhere in the 109-field ID scheme (they are numbering gaps). Cross-Validation explicitly includes B5, which the Prompt column omits entirely. The `field-012-b0.md` file has already been corrected to `B1, B4, B5` to match Cross-Validation, but this creates a permanent mismatch with the xlsx that blocks `compare_xlsx_to_md.py` from returning 0.

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 12 | B0 | Quality Rating | 综合质量等级 |
| 13 | B1 | National "Double High" Status | 双高计划 |
| 14 | B4 | Provincial Recognition | 省级示范/骨干 |
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 |

Two possibilities: the dash in "B1-B4" is a typo meaning "B1, B4, B5", or B2/B3 are reserved for future fields. The latter leaves B5's role unexplained.

## Recommended Solutions

**Option A — Confirm typo with data team, fix xlsx row 15**

Ask the data team: is "B1-B4" a dash-notation typo for "B1, B4, B5"? If confirmed, they correct the Prompt column in xlsx row 15 to read "B1, B4, B5". The md then matches xlsx perfectly; `compare_xlsx_to_md.py` returns 0 with no ongoing drift.

> Pros: eliminates the mismatch entirely, restores SSOT integrity, enables clean automated drift detection. Cons: requires data team action before the issue can close.

**Option B — Accept md correction, acknowledge xlsx will stay mismatched**

Leave `field-012-b0.md` as corrected to `B1, B4, B5` (matching Cross-Validation). The xlsx remains as-is. The mismatch is documented, and the `compare_xlsx_to_md.py` non-zero exit code for B0 is an expected baseline until the data team revises the xlsx.

> Pros: no revert needed, md faithfully reflects intended formula. Cons: `compare_xlsx_to_md.py` will always flag B0; the mismatch cannot be auto-resolved without xlsx changes.

**Option C — Revert md to match xlsx, defer clarification**

Revert `field-012-b0.md` back to "B1-B4" to match the xlsx Prompt column, and register the question in the issues backlog: are B2/B3 planned for future use? This option preserves the xlsx as authoritative but leaves the formula unverifiable (B2/B3 do not exist, B5 is unexplained).

> Pros: xlsx remains source of truth. Cons: formula remains unverifiable; B5's dependency is unexplained; blocks understanding of the actual B0 computation.

## 问题（中文）

B0（综合质量等级，一个 COMPUTED 计算字段）在 xlsx 第 15 行有两处相互矛盾的依赖声明：

- **Prompt 列**写的是 `based on B1-B4`，语义上暗示一个范围（B1 到 B4，含 B1、B2、B3、B4）
- **Cross-Validation 列**写的是 `Depends on B1,B4,B5`，是逗号分隔的显式列表

问题在于：B2 和 B3 在全部 109 个字段的编号体系中根本不存在（它们是编号缺口）。Cross-Validation 明确包含了 B5，而 Prompt 列完全没提 B5。`field-012-b0.md` 已更正为匹配 Cross-Validation 的 `B1, B4, B5`，但这造成了与 xlsx 的持续不匹配，导致 `compare_xlsx_to_md.py` 无法返回 0。

两种可能：`B1-B4` 的短横线是拼写错误（实际想说 B1, B4, B5），或者 B2/B3 为未来字段预留。若是后者，则 B5 的作用完全没有被解释。

## 推荐方案（中文）

**方案 A — 确认拼写错误，由数据团队修复 xlsx 第 15 行**

向数据团队确认：`B1-B4` 是否是短横线表示法的笔误，实际意图是 `B1, B4, B5`？若是，由数据团队将 xlsx 第 15 行 Prompt 列修正为 `B1, B4, B5`。md 与 xlsx 完全一致，`compare_xlsx_to_md.py` 返回 0，无持续漂移。

> 优点：彻底消除不匹配，恢复 SSOT 完整性，支持干净的自动漂移检测。缺点：需要数据团队介入才能结案。

**方案 B — 接受 md 更正，承认 xlsx 持续不匹配**

保持 `field-012-b0.md` 已更正为 `B1, B4, B5`（匹配 Cross-Validation）。xlsx 维持原样。记录差异，说明这是已知基线，直到数据团队修订 xlsx 后 `compare_xlsx_to_md.py` 才能对 B0 返回 0。

> 优点：无需回退，md 忠实反映预期公式。缺点：B0 永远被 compare 工具标记；不经 xlsx 修改无法自动解决。

**方案 C — 回退 md 匹配 xlsx，暂缓澄清**

将 `field-012-b0.md` 回退到匹配 xlsx Prompt 列的 `B1-B4`，同时在 issues backlog 登记：B2/B3 是否为未来字段预留？此方案维持 xlsx 的权威性，但公式暂不可验证（B2/B3 不存在，B5 作用未知）。

> 优点：维护 xlsx 作为权威源。缺点：公式不可验证，B5 的依赖关系无解释，阻塞对 B0 实际计算逻辑的理解。

---

## Glossary

> **COMPUTED field**: 计算字段（由其他字段派生，非 LLM 直抽）
> **numbering gap**: 编号缺口（B2/B3 在字段 ID 体系中不存在）
> **dash notation**: 短横线表示法（B1-B4 的语义歧义：范围还是分隔符）
> **comma-separated list**: 逗号分隔列表（显式枚举，不暗示范围）
> **automated drift detection**: 自动漂移检测（compare_xlsx_to_md.py 的核心功能）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
| --- | --- | --- |
| COMPUTED field | 计算字段（由其他字段派生，非 LLM 直抽） | COMPUTED field |
| numbering gap | 编号缺口（B2/B3 在字段 ID 体系中不存在） | numbering gap |
| dash notation | 短横线表示法（B1-B4 的语义歧义：范围还是分隔符） | dash notation |
| comma-separated list | 逗号分隔列表（显式枚举，不暗示范围） | comma-separated list |
| automated drift detection | 自动漂移检测 | automated drift detection |
| Cross-Validation | 交叉验证规则 | Cross-Validation |
| SSOT | 单一数据源（Single Source of Truth） | Single Source of Truth |
