# 04 Route Column Conflates LLM Routing with Data Source Type

## Problem

The 04 xlsx uses a single `Route` column to represent two orthogonal concepts:

1. **Source** — the data origin type (LLM, DATABASE, COMPUTED, SCRAPE, MANUAL, TEMPLATE)
2. **Route** — the CN-to-EN translation strategy for LLM fields (A: DIRECT, B: Translation, C: Template)

These concepts are independent. A field can be LLM + A: DIRECT, LLM + B: Translation, DATABASE + (no Route), or COMPUTED + (no Route). Mixing them into one column destroys this expressiveness — for example, a COMPUTED field should not need a translation Route at all, yet 04 mds show `## Route` blocks containing `COMPUTED`.

The inconsistency is concrete:
- J7a has `Route = COMPUTED` — this is a Source value, not a Route value
- J2b has `Route = A: DIRECT` — this is a genuine Route value

This means 04 mds use `## Route` blocks for what 02 mds call `## Source` blocks, creating divergent naming for the same concept across series.

| seq | Field ID | EN Label | ZH Label |
|-----|----------|----------|----------|
| 90 | J2a | Degree Program Tuition | 学历教育学费 |
| 91 | J2b | Language Program Tuition | 汉语培训学费 |
| 93 | J6 | Regional Cost Level | 区域费用水平 |
| 94 | J7a | Year 1 Total — Degree Program | 首年总费用（学历） |
| 95 | J7b | Year 1 Total — Language Prep | 首年总费用（语言预科） |
| 96 | J8 | Payment Methods | 缴费方式 |
| 97 | J9 | Average Meal Cost | 平均餐费 |
| 98 | J9m | Estimated Monthly Meal Cost | 预估月餐费 |

## Recommended Solutions

**Option A — Split Route into Source + Route columns (align with 02/03 system)**

The data team updates the 04 xlsx to use two separate columns:
- Column `Source`: one of {LLM, DATABASE, COMPUTED, SCRAPE, MANUAL, TEMPLATE}
- Column `Route`: one of {A: DIRECT, B: Translation, C: Template} — only populated when Source = LLM

This aligns 04 with the 02 system (which uses `Source`) and the 03 system (which adds `Route` on top). All downstream consumers — field mds, compare_xlsx_to_md.py, the IngestCollegeRequest validator — see a consistent two-dimensional signal. Pros: clean schema, eliminates the naming divergence forever. Cons: requires data team xlsx revision and re-parse of 04 mds.

> "does a COMPUTED field need translation?" — with Option A the answer is trivially no: Source=COMPUTED, Route=(blank).

**Option B — Short-term: normalize in compare_xlsx_to_md.py schema mapping**

The parsing script treats any `Route = "COMPUTED"` value as a Source signal rather than a Route signal. The md output continues to use `## Source` blocks (not `## Route`) for these fields, restoring consistency with the 02 series naming. Pros: no xlsx change required, works immediately. Cons: schema mapping is a hidden convention that new contributors will not intuit; does not fix the root cause.

**Option C — Accept the divergence, document it**

Accept that 04 mds use `## Route` blocks where 02 mds use `## Source` blocks, and add a note in the 04 series documentation explaining the naming difference. Pros: zero rework. Cons: ongoing confusion for anyone reading across series.

---

## 问题（中文）

04 xlsx 使用单一的 `Route` 列来表达两个正交的概念：

1. **Source（数据来源）** — 数据的来源类型（LLM、DATABASE、COMPUTED、SCRAPE、MANUAL、TEMPLATE）
2. **Route（翻译路线）** — LLM 字段的中译英策略（A: DIRECT、B: Translation、C: Template）

这两个概念是相互独立的。一个字段可以是 LLM + A: DIRECT、LLM + B: Translation、DATABASE +（无 Route）、或 COMPUTED +（无 Route）。将它们混在同一个列中会丧失表达能力——例如，COMPUTED 字段根本不需要翻译 Route，但 04 的 md 文件在 `## Route` 块中却出现了 `COMPUTED`。

不一致性具体表现为：
- J7a 的 `Route = COMPUTED` — 这是 Source 值，不是 Route 值
- J2b 的 `Route = A: DIRECT` — 这是真正的 Route 值

这导致 04 的 md 使用 `## Route` 块来表示 02 的 md 用 `## Source` 块表达的概念，跨 series 出现了命名分歧。

| 序号 | 字段ID | 英文名 | 中文名 |
|------|--------|--------|--------|
| 90 | J2a | Degree Program Tuition | 学历教育学费 |
| 91 | J2b | Language Program Tuition | 汉语培训学费 |
| 93 | J6 | Regional Cost Level | 区域费用水平 |
| 94 | J7a | Year 1 Total — Degree Program | 首年总费用（学历） |
| 95 | J7b | Year 1 Total — Language Prep | 首年总费用（语言预科） |
| 96 | J8 | Payment Methods | 缴费方式 |
| 97 | J9 | Average Meal Cost | 平均餐费 |
| 98 | J9m | Estimated Monthly Meal Cost | 预估月餐费 |

## 推荐方案（中文）

**方案 A — 将 Route 拆分为 Source + Route 两列（与 02/03 系统对齐）**

数据团队将 04 xlsx 更新为两列：
- `Source` 列：取值为 {LLM, DATABASE, COMPUTED, SCRAPE, MANUAL, TEMPLATE} 之一
- `Route` 列：取值为 {A: DIRECT, B: Translation, C: Template} 之一，仅在 Source = LLM 时填写

这使 04 与 02 系统（使用 Source）和 03 系统（在 Source 基础上加 Route）保持一致。所有下游消费者（field md、compare_xlsx_to_md.py 脚本、IngestCollegeRequest 校验器）都看到一致的两维信号。优点：模式干净，彻底消除命名分歧；缺点：需要数据团队修订 xlsx 并重新解析 04 mds。

**方案 B — 短期方案：在 compare_xlsx_to_md.py 的 schema mapping 中做规范化**

解析脚本将任何 `Route = "COMPUTED"` 的值识别为 Source 信号而非 Route 信号。md 输出继续使用 `## Source` 块（而非 `## Route`）来描述这些字段，从而恢复与 02 系列命名的一致性。优点：无需修改 xlsx，立即生效；缺点：schema mapping 是隐藏约定，新贡献者不会直觉理解，不解决根本问题。

**方案 C — 接受分歧，补充文档**

接受 04 md 的 `## Route` 块与 02 md 的 `## Source` 块存在命名差异这一现状，在 04 系列文档中添加说明注释。优点：零返工；缺点：跨 series 持续产生混淆。

---

## Glossary

> **conflates**: 混淆、合并（将两个不同概念混入同一字段，导致语义模糊）
> **orthogonal**: 正交的、相互独立的（两个概念在逻辑上互不相干，合并后信息会丢失）
> **expressiveness**: 表达能力（一个字段能传达不同维度信息的程度）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| conflate | 混淆、合并（将两个不同概念混入同一字段，导致语义模糊） | conflate |
| orthogonal | 正交的、相互独立的（两个概念在逻辑上互不相干，合并后信息会丢失） | orthogonal |
| expressiveness | 表达能力（一个字段能传达不同维度信息的程度） | expressiveness |
| Source | 数据来源类型（LLM 直抽 / DATABASE 数据库 / COMPUTED 计算字段 / SCRAPE 爬取 / MANUAL 人工 / TEMPLATE 模板） | Source |
| Route | 中译英翻译策略（A: DIRECT 直用 / B: Translation 翻译 / C: Template 模板） | Route |
