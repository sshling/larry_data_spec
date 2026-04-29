# 05 Series "Tier 3" Title Misleads on Field Priority

## Problem

The 05 series is titled "Tier 3 Templates," implying it covers only low-priority fields. However, 3 of its 9 TEMPLATE source fields in the 02 xlsx are Tier 1: E4, F4, and K12. Only 2 of the 9 fields are actually Tier 3 (L2, C15). The series title conflates two distinct concepts — TEMPLATE (source mechanism: constant value requiring zero LLM calls) and Tier (extraction priority) — leading to a misleading implication that all fields in this series are low-priority.

| seq | Field ID | EN Label | ZH Label | Tier | Source |
|-----|----------|----------|----------|------|--------|
| 38 | E4 | Visa Support | 签证类型 | 1 | TEMPLATE |
| 50 | F4 | Required Documents | 申请材料 | 1 | TEMPLATE |
| 84 | K12 | Post-Graduation Work & Visa Options | 毕业后签证/工作选项 | 1 | TEMPLATE |
| 49 | F3 | Academic Calendar | 学年校历 | 2 | TEMPLATE |
| 51 | F5 | Health Check Requirement | 体检要求 | 2 | TEMPLATE |
| 52 | F6 | Age Requirement | 年龄要求 | 2 | TEMPLATE |
| 88 | L3 | Bilateral Degree Recognition | 双边学历互认 | 2 | TEMPLATE |
| 87 | L2 | Credential Verified (CHESICC) | 学信网可查 | 3 | TEMPLATE |
| 28 | C15 | Post-Diploma Pathway (Zhuanben) | 专升本说明 | 3 | TEMPLATE |

## Recommended Solutions

**Option A — Rename series to decouple title from Tier distribution**

Rename the 05 series directory and main file to something like "Shared Templates (All Tiers)" or "Constant-Value Fields." Add a clarifying note in `prompt-master-(fixed).md`: "TEMPLATE fields span all Tier levels. TEMPLATE means constant value across all colleges, not low priority." Pros: eliminates the misleading label, self-documenting. Cons: requires renaming files and updating all references.

**Option B — Keep title, add prominent Tier warning in series documentation**

Add a Tier-distribution table and warning banner at the top of `05-templates-(tier-3)/templates-(tier-3).md` stating that TEMPLATE does not imply Tier 3. Pros: no renaming cost, preserves existing links. Cons: readers must still read the disclaimer; the title remains permanently misleading.

**Option C — Confirm with data team whether E4/F4/K12 are truly constant**

Verify with the data team whether E4, F4, and K12 truly hold the same constant value across all 1,554 colleges (e.g., same visa policy text), or whether they were mislabeled as TEMPLATE. If they are not constant, their TEMPLATE source label is wrong and should be corrected upstream. Pros: resolves root-cause ambiguity. Cons: requires data team input before the issue can be closed.

## 问题（中文）

05 系列标题为"Tier 3 Templates"，暗示其只覆盖低优先级字段。但该系列在 02 xlsx 中的 9 个 TEMPLATE 字段有 3 个实际上是 Tier 1：E4、F4 和 K12。全部 9 个字段中只有 2 个是 Tier 3（L2、C15）。系列标题混淆了两个截然不同的概念——TEMPLATE（来源机制：常量值，无需 LLM 调用）和 Tier（抽取优先级）——导致产生误导性含义，读者会以为该系列所有字段都是低优先级的。

## 推荐方案（中文）

**方案 A — 重命名系列，解耦标题与 Tier 分布**

将 05 系列目录和主文件重命名为"Shared Templates (All Tiers)"或"Constant-Value Fields"等不含 Tier 暗示的名称。在 `prompt-master-(fixed).md` 中添加澄清说明："TEMPLATE 字段覆盖所有 Tier 级别。TEMPLATE 意味着对所有院校为常量值，不等于低优先级。" 优点：消除误导性标题，内容自文档化。缺点：需要重命名文件并更新所有引用。

**方案 B — 保留标题，在系列文档中添加显著的 Tier 警告**

在 `05-templates-(tier-3)/templates-(tier-3).md` 顶部添加 Tier 分布表和警告横幅，说明 TEMPLATE 不等于 Tier 3。优点：无重命名成本，保留现有链接。缺点：读者仍需主动阅读免责声明；标题的误导性将永久存在。

**方案 C — 与数据团队确认 E4/F4/K12 是否真的是常量**

向数据团队确认 E4、F4 和 K12 是否真的对全部 1,554 所院校持有相同常量值（例如相同的签证政策文本），还是被错误标记为 TEMPLATE。如果不是常量，则其 TEMPLATE 来源标签本身有误，需在上游修正。优点：解决根本原因的不确定性。缺点：需要数据团队介入，issue 才能关闭。

---

## Glossary

> **constant value**: a fixed value that is the same across all 1,554 colleges (requires zero LLM extraction calls)
> **misleading implication**: a meaning that is implied but inaccurate, leading to wrong conclusions
> **conflate**: to mix up or blur two different concepts as if they were the same
> **deprioritize**: to treat something as lower priority than it actually is

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| constant value | 常量值（对所有 1,554 所院校相同的固定值，零 LLM 调用） | constant value |
| misleading implication | 误导性含义（暗示但不准确，导致错误结论） | misleading implication |
| conflate | 混淆（将两个不同概念混为一谈） | conflate |
| deprioritize | 降级处理（当作比实际更低的优先级） | deprioritize |
| TEMPLATE | 模板字段（来源机制：常量值，无需 LLM 提取） | TEMPLATE |
| Tier | 优先级等级（Tier 1 = 最高优先级） | Tier |
| Tier 3 | 低优先级字段（Tier 1 > Tier 2 > Tier 3） | Tier 3 |
