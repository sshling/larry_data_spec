# 02 vs 04 Xlsx Schema Mismatch

## Problem

The 02 xlsx (`02_Prompt Master (FIXED).xlsx`) defines its schema across 15 columns: `Field ID`, `Section`, `EN Label`, `ZH Label`, `Tier`, `Source`, `Expected Format`, `Prompt (Chinese)`, `Fallback Prompt`, `Validation Rule`, `Example Response`, `Hallucination Risk`, `Cross-Validation`, `Batch Group`, `Notes`.

The 04 xlsx (`04_Fees Extraction.xlsx`) uses only 13 columns: `Field ID`, `Section`, `EN Label`, `ZH Label`, `Tier`, `Format`, `Route`, `Prompt (Chinese)`, `Fallback`, `Validation Rule`, `Example Response`, `Hall.`, `Batch`.

Three columns present in 02 are completely absent from 04: `Source`, `Cross-Validation`, and `Notes`. Additionally, several column names differ between the two schemas even when the intent is the same:

| 02 column name | 04 column name | semantic meaning |
|---|---|---|
| Source | Route | field data source type |
| Expected Format | Format | expected output format |
| Fallback Prompt | Fallback | LLM fallback instruction |
| Hallucination Risk | Hall. | hallucination risk level |
| Batch Group | Batch | LLM batch grouping |

The 04-derived md files use section headers `## Format`, `## Route`, `## Fallback`, `## Hall.`, `## Batch` — structurally different from the `## Expected Format`, `## Source`, `## Fallback Prompt`, `## Hallucination Risk`, `## Batch Group` headers found in 02-derived md files. The current parser `compare_xlsx_to_md.py` adapts via JSON headers and works today, but future tools such as `validate_against_contract.py` and `generate_typed_class.py` would be blocked by this mismatch — they assume a uniform column layout across all series.

## Recommended Solutions

**Option A — Ask data team to align 04 xlsx to 02's 15-column schema**

Request that the data team adds the three missing columns (`Source`, `Cross-Validation`, `Notes`) to `04_Fees Extraction.xlsx` and renames the five columns to match 02's naming. This makes both xlsx files structurally identical, enabling uniform downstream tooling.

Pros: eliminates schema divergence at the source; uniform tooling becomes trivial; aligns with the SSOT principle. Cons: requires data team action and may delay the 04 pipeline.

> "Do downstream tools need schema alignment?" — Yes, future contract-validation and code-generation tools require it.

**Option B — Declare a schema alias map in `scripts/schema_alias.json`**

Instead of modifying the xlsx files, document the column renames and absences in a JSON alias file that downstream tools consult at runtime. The alias map declares `Source` <-> `Route`, `Hallucination Risk` <-> `Hall.`, and marks `Cross-Validation` / `Notes` as absent from 04.

Pros: no changes to xlsx source files; works for existing tools. Cons: every future tool must read and apply the alias map — a hidden dependency that is easy to forget or misconfigure; does not actually unify the schema.

**Option C — Accept the mismatch; use per-series adapters in all future tools**

Treat the schema divergence as a known invariant and build adapters into each tool that consumes both series. Each tool is responsible for mapping 02-style headers to 04-style headers internally.

Pros: no upstream coordination required. Cons: adapters must be replicated in every tool; the divergence grows over time as new columns are added to one series but not the other; high ongoing maintenance cost.

---

## 问题（中文）

`02_Prompt Master (FIXED).xlsx` 的表结构包含 15 列：`Field ID`、`Section`、`EN Label`、`ZH Label`、`Tier`、`Source`、`Expected Format`、`Prompt (Chinese)`、`Fallback Prompt`、`Validation Rule`、`Example Response`、`Hallucination Risk`、`Cross-Validation`、`Batch Group`、`Notes`。

`04_Fees Extraction.xlsx` 只有 13 列：`Field ID`、`Section`、`EN Label`、`ZH Label`、`Tier`、`Format`、`Route`、`Prompt (Chinese)`、`Fallback`、`Validation Rule`、`Example Response`、`Hall.`、`Batch`。

02 表中有 3 列在 04 表中完全缺失：`Source`、`Cross-Validation`、`Notes`。此外，有 5 列的名称虽然语义相同但写法不同：

| 02 列名 | 04 列名 | 语义 |
|---|---|---|
| Source | Route | 字段数据来源类型 |
| Expected Format | Format | 期望输出格式 |
| Fallback Prompt | Fallback | LLM 回退指令 |
| Hallucination Risk | Hall. | 幻觉风险等级 |
| Batch Group | Batch | LLM 批处理分组 |

由 04 生成的 md 文件使用 `## Format`、`## Route`、`## Fallback`、`## Hall.`、`## Batch` 作为章节标题，而由 02 生成的 md 文件使用 `## Expected Format`、`## Source`、`## Fallback Prompt`、`## Hallucination Risk`、`## Batch Group`。当前解析器 `compare_xlsx_to_md.py` 通过 JSON 头信息自动适配，两个系列可以共存。但未来工具（如 `validate_against_contract.py` 和 `generate_typed_class.py`）需要假设所有 series 的列布局统一，否则将无法工作。

## 推荐方案（中文）

**方案 A — 协调数据团队将 04 xlsx 对齐至 02 的 15 列结构**

请求数据团队在 `04_Fees Extraction.xlsx` 中补充缺失的 3 列（`Source`、`Cross-Validation`、`Notes`），并将 5 个列名改为与 02 一致。统一后两个 xlsx 表结构完全相同，下游工具无需做系列适配。

优点：从根源消除 schema 差异；统一下游工具开发简单；符合 SSOT 原则。缺点：需要数据团队配合；可能影响 04 系列上线进度。

**方案 B — 在 `scripts/schema_alias.json` 中声明 schema 别名映射**

不修改 xlsx 源文件，而是将列名对应关系和缺失列信息记录在 JSON 别名文件中，供下游工具在运行时查询。别名映射声明 `Source` <-> `Route`、`Hallucination Risk` <-> `Hall.`，并将 `Cross-Validation` / `Notes` 标记为 04 系列缺失。

优点：无需修改 xlsx 源文件；对现有工具有效。缺点：每个未来工具都必须读取并应用别名映射，存在隐藏依赖容易遗漏或配置错误；schema 差异并未真正消除。

**方案 C — 接受差异，在所有未来工具中内置按 series 的适配器**

将 schema 差异作为已知不变量，在每个同时处理 02 和 04 系列工具内部署适配器。适配器负责将 02 风格表头映射为 04 风格表头。

优点：无需上游协调。缺点：适配器逻辑必须在每个工具中复制；随着时间推移，一个系列新增列而另一个未新增时，差异会持续扩大；长期维护成本高。

---

## Glossary

> **schema**: xlsx 文件的列定义结构——即存在哪些列及其命名方式
> **downstream**: 下游系统/工具——消费当前流水线产出数据的系统（如 `validate_against_contract.py`、`generate_typed_class.py`）
> **alignment**: 对齐/统一——使两个数据源共享相同表结构的行为
> **SSOT**: 单一数据源（Single Source of Truth）——任何数据仅有一个权威存放位置

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| schema | 表结构/模式（xlsx 文件的列定义） | schema |
| downstream | 下游（依赖当前数据输出的系统或工具） | downstream |
| alignment | 对齐/统一 | alignment |
| SSOT | 单一数据源（Single Source of Truth） | Single Source of Truth |