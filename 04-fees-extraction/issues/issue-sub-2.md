# xlsx Row 24 Says "4 LLM Fields" but Lists 5 — Upstream Typo

## Problem

xlsx row 24 ("7." rule) contains a self-contradictory statement: the text reads `4 LLM fields` but the parenthetical list that follows contains **five** field IDs — J2a, J2b, J3, J8, and J9. The derived `fees-extraction.md:102` faithfully reproduces the same text verbatim, propagating the inconsistency. The `field-index.md` statistics row independently tallies `LLM fields | 5`, which is correct.

## Recommended Solutions

**Option A — Data team corrects xlsx; derived md follows**

The data team updates xlsx row 24 from `4 LLM fields` to `5 LLM fields`. Once the upstream source is corrected, `fees-extraction.md` can be updated to match. Pros: maintains SSOT discipline — md drift is avoided by never changing md without an upstream change. Cons: requires coordination with the data team; no change occurs in this repo until upstream is fixed.

> "Do NOT fix derived md alone — md currently matches xlsx; changing md only would create md/xlsx drift and break `compare_xlsx_to_md.py`."

**Option B — No action; document the discrepancy**

Accept that the issue exists in both xlsx and derived md, and note it in the issue tracker. No change is made to either file. Pros: zero risk of SSOT drift. Cons: the typo remains visible to any reader of the xlsx or derived md.

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 090 | J2a | Degree Program Tuition | 学历教育学费 |
| 091 | J2b | Language Program Tuition | 汉语培训学费 |
| 092 | J3 | Accommodation Fee | 住宿费 |
| 096 | J8 | Payment Methods | 缴费方式 |
| 097 | J9 | Average Meal Cost | 平均餐费 |

## 问题（中文）

xlsx 第 24 行（"7." 规则）存在一处自相矛盾的描述：文字写的是 `4 LLM fields`（4 个 LLM 字段），但后面括号中列出的字段 ID 有 **5 个**——J2a、J2b、J3、J8、J9。派生文档 `fees-extraction.md:102` 逐字复述了同一内容，将该矛盾一并传递。`field-index.md` 的统计行独立计数为 `LLM fields | 5`，是正确的。

## 推荐方案（中文）

**方案 A — 数据团队修正 xlsx，派生 md 随之更新**

数据团队将 xlsx 第 24 行的 `4 LLM fields` 改为 `5 LLM fields`。上游源文件更正后，再同步更新 `fees-extraction.md`。优点：遵守 SSOT 纪律——不在上游未变的情况下单独改 md，避免派生文档与源文件产生漂移。缺点：需要与数据团队协调，本仓库在此之前不会有任何变更。

> "不要单独修复派生 md——md 当前与 xlsx 保持一致；单独改 md 会造成 md/xlsx 漂移，破坏 `compare_xlsx_to_md.py` 的校验能力。"

**方案 B — 不做任何修改，仅记录差异**

接受该矛盾同时存在于 xlsx 和派生 md 中，在 issue 跟踪系统中记录说明，不对任何文件进行修改。优点：零 SSOT 漂移风险。缺点：该笔误对 xlsx 和派生 md 的任何读者仍然可见。

---

## Glossary

> **upstream typo**: 上游笔误（指数据源 xlsx 文件中存在的错误，而非派生 md 自身的问题）
> **faithfully reproduces**: 忠实复述（派生文档准确反映上游源文件的原始内容，不多不减）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| upstream typo | 上游笔误（指数据源 xlsx 文件中存在的错误，而非派生 md 自身的问题） | upstream typo |
| faithfully reproduces | 忠实复述（派生文档准确反映上游源文件的原始内容，不多不减） | faithfully reproduces |
| SSOT | Single Source of Truth，单一数据源 | SSOT |
| derived md | 派生 markdown 文档（由 xlsx 解析生成的文档） | derived md |
