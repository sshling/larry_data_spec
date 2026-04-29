# Batch F — Fees Batch Semantic Mapping Undefined

## Problem

All five LLM fields in the 04 xlsx carry `Batch = F` in their Batch column, but the meaning of `F` is never explicitly defined in the 04 series documentation. Meanwhile, the 02 series uses integer batch numbers (1–12), and the `10-batch-groups` series — the SSOT for batch definitions — lists a **Fees (International)** batch labeled `F` with fields J2a, J2b, J3, J6, J8, J9. The 04 xlsx does not state whether its `F` is the same batch, or what numeric ID it maps to.

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 090 | J2a | Degree Program Tuition | 学历教育学费 |
| 091 | J2b | Language Program Tuition | 汉语培训学费 |
| 092 | J3 | Accommodation Fee | 住宿费 |
| 093 | J6 | Regional Cost Level | 区域费用水平 |
| 096 | J8 | Payment Methods | 缴费方式 |
| 097 | J9 | Average Meal Cost | 平均餐费 |

This creates ambiguity: if data team tooling interprets `F` numerically (e.g., as batch 6, since `F` is hexadecimal for 15), the wrong field group could be extracted or scheduled. Implementers reading `fees-extraction.md` have no authoritative reference to confirm that `F` = the Fees batch defined in `10-batch-groups`.

## Recommended Solutions

**Option A — Declare F as Batch 12 in fees-extraction.md, cross-reference 10-batch-groups (recommended)**

In `fees-extraction.md` § Batch, explicitly state that `F = Batch 12 (Fees Batch)`, identical to the Fees (International) entry in `10-batch-groups`. Add a note that Batch F is tracked separately from numeric batches 1–12 and that implementers should use `10-batch-groups` as the authoritative batch registry.

> "All five LLM fields in this series use Batch = F, denoting the Fees (International) batch (Batch 12 in the 12-batch schema, defined separately in 10-batch-groups)."

Pros: aligns all series on a single authoritative source; makes `F` unambiguous for data team tooling; low implementation cost. Cons: requires updating `fees-extraction.md`.

**Option B — Replace F with numeric batch ID 12 in the 04 xlsx**

Data team replaces the letter code `F` with `12` (or a distinct label such as `F (Fees)`) in the 04 xlsx Batch column for all five LLM fields, matching the 10-batch-groups naming convention directly.

Pros: removes the alphabetic ambiguity entirely; tooling can treat all batches uniformly as integers or strings. Cons: requires upstream xlsx change; must be coordinated with data team.

**Option C — Leave as-is, document in 04 issues**

No structural change. Record the ambiguity in `issues/` and deferred until data team tooling clarifies the interpretation of letter codes.

Pros: no immediate change required. Cons: ambiguity persists; blocks safe implementation of batch scheduling logic.

---

## 问题（中文）

04 xlsx 中所有 5 个 LLM 字段的 Batch 列均标注为 `F`，但 `F` 的语义从未在 04 系列文档中明确说明。与此同时，02 系列使用数字批次号（1–12），而 `10-batch-groups` 系列（批处理分组的 SSOT 权威源）列出的是标号为 `F` 的 Fees (International) 批次，包含字段 J2a、J2b、J3、J6、J8、J9。04 xlsx 没有说明 `F` 是否与之相同，也没有说明它对应哪个数字批次。

| 序号 | 字段ID | 英文名 | 中文名 |
|---|---|---|---|
| 090 | J2a | Degree Program Tuition | 学历教育学费 |
| 091 | J2b | Language Program Tuition | 汉语培训学费 |
| 092 | J3 | Accommodation Fee | 住宿费 |
| 093 | J6 | Regional Cost Level | 区域费用水平 |
| 096 | J8 | Payment Methods | 缴费方式 |
| 097 | J9 | Average Meal Cost | 平均餐费 |

这造成歧义：如果数据团队的工具将 `F` 作数值解释（如按十六进制解读为 15），可能调度到错误的字段组。阅读 `fees-extraction.md` 的实施者也没有权威参考来确认 `F` 对应 `10-batch-groups` 中定义的哪个批次。

## 推荐方案（中文）

**方案 A — 在 fees-extraction.md 中声明 F=Batch 12，交叉引用 10-batch-groups（推荐）**

在 `fees-extraction.md` 的 Batch 章节中明确注明 `F = Batch 12 (Fees Batch)`，与 `10-batch-groups` 中的 Fees (International) 条目完全一致。增加注释说明 Batch F 独立于数字批次 1–12 运行，实施者应以 `10-batch-groups` 作为权威批次注册表。

> "本系列所有 5 个 LLM 字段使用 Batch = F，表示 Fees (International) 批次（在 12 批次体系中为 Batch 12，在 10-batch-groups 中单独定义）。"

优点：所有系列对齐单一权威源；消除 `F` 对数据团队工具的歧义；改造成本低。缺点：需要更新 `fees-extraction.md`。

**方案 B — 在 04 xlsx 中将 F 替换为数字批次号 12**

数据团队将 04 xlsx Batch 列中所有 5 个 LLM 字段的字母码 `F` 替换为 `12`（或明确标注为 `F (Fees)`），与 10-batch-groups 的命名规范直接对齐。

优点：从根本上消除字母歧义；工具可将所有批次统一作为整数或字符串处理。缺点：需要上游 xlsx 变更；必须与数据团队协调。

**方案 C — 维持现状，在 04 issues 中记录**

不做结构性改动。将歧义记录在 `issues/` 中，延后至数据团队工具明确字母批次解释规则后再处理。

优点：无须立即变更。缺点：歧义持续存在；阻断批处理调度逻辑的安全实施。

---

## Glossary

> **semantics（语义）**: 符号或代码所被赋予的含义——在此语境下，指字母 `F` 在批次系统中代表哪个数值或类别
> **dedicated（专用）**: 被单独分配给某一特定功能或场景，不与其他用途共用
> **ambiguity（歧义）**: 同一符号可被一种以上方式解释的情况，在此语境下会导致错误的处理风险

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| semantics | 语义（符号或代码所代表的实际含义） | semantics |
| dedicated | 专用的（专门为某一功能或场景设计，不与其他用途共用） | dedicated |
| ambiguity | 歧义（同一符号可作多种解释，引发处理风险） | ambiguity |
| batch | 批处理分组（将多个字段合并为一次 LLM 调用） | batch |
| F | Fees (International) 批次标识，对应 Batch 12 | F (Fees Batch) |
| SSOT | Single Source of Truth，单一权威源 | SSOT |