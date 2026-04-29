# Hallucination Risk Column Has Four Incompatible Formats

## Problem

The Hallucination Risk column (present across all 101 fields in the xlsx) uses four mutually incompatible encoding formats simultaneously. No downstream consumer can process this column without explicit normalization, and no canonical type constraint can be enforced.

The actual distribution of values:

| Value | Count | Example fields |
|---|---|---|
| `M` | 41 | A1, A5, etc. |
| `(null)` | 21 | 11 LLM fields + all COMPUTED/TEMPLATE/SCRAPE/MANUAL source types |
| `N/A` | 16 | A2 (DATABASE), N1 (COMPUTED), etc. |
| `H` | 10 | E1, etc. |
| `L` | 9 | A8, etc. |
| `MEDIUM` | 3 | D8, J6, L6 |
| `MEDIUM — some colleges publish prominently, others do not` | 1 | B5 (full prose sentence, not a token) |

B5 is the most extreme outlier: a single cell contains a full sentence instead of a token. Additionally, the 21 null cells include 11 LLM fields whose retry strategy is undefined — those fields may receive no special handling at all during extraction.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 |

**Option A — Standardize to H / M / L / N/A four-token enum; move all prose to Notes**

Enforce `H` (High), `M` (Medium), `L` (Low), `N/A` as the only four valid values. Move any descriptive text (like the B5 prose sentence) to the Notes column. Fill the 21 null cells — prioritizing the 11 LLM fields first since their retry strategy is currently undefined.

- **Pros**: Machine-readable, enforceably typed, downstream switching logic becomes reliable, resolves 11 undefined retry strategies
- **Cons**: Requires上游 xlsx 修订 + downstream parser update; B5 prose relocated but content must be preserved

> The switching logic downstream (`if risk == 'H'`) silently fails on `MEDIUM` (wrong case) and the prose entry (no match at all), making risk-tier routing unreliable.

**Option B — Treat null as N/A for non-LLM fields; keep existing values as-is for LLM fields**

For the 21 null cells: apply N/A to all non-LLM source types (COMPUTED/TEMPLATE/SCRAPE/MANUAL) and leave LLM nulls as-is (they are already being handled by the retry gradient). No changes to existing H/M/L/MEDIUM values.

- **Pros**: Minimal churn, resolves null ambiguity for non-LLM fields, LLM retry already has a separate mechanism
- **Cons**: 11 LLM fields still have undefined risk; format cocktail (H/M/L/MEDIUM/prose) remains for LLM subset; inconsistent treatment across source types

**Option C — Nullify all nulls with PM/RA confirmation; standardize MEDIUM → M**

Fill every null with a PM/RA-confirmed value (H/M/L/N/A per field). Simultaneously normalize `MEDIUM` → `M` and relocate the B5 prose to Notes.

- **Pros**: Complete resolution, full canonical encoding, no undefined retry paths
- **Cons**: Requires PM/RA decisions on 11 LLM fields + 10 non-LLM fields; highest coordination cost

---

## 问题（中文）

xlsx 的 Hallucination Risk 列（全部 101 个字段均有此列）同时混用了四种互不兼容的格式：单字母代码（H/M/L）、全词代码（MEDIUM）、N/A，以及自由文本（一条完整的句子）。没有任何下游消费者能在不做显式规范化的情况下处理这个列，也无法对其施加任何类型约束。

实际值分布如下：

| 值 | 数量 | 示例字段 |
|---|---|---|
| `M` | 41 | A1、A5 等 |
| `(null)` | 21 | 11 个 LLM 字段 + 全部 COMPUTED/TEMPLATE/SCRAPE/MANUAL 来源类型 |
| `N/A` | 16 | A2 (DATABASE)、N1 (COMPUTED) 等 |
| `H` | 10 | E1 等 |
| `L` | 9 | A8 等 |
| `MEDIUM` | 3 | D8、J6、L6 |
| `MEDIUM — some colleges publish prominently, others do not` | 1 | B5（完整句子，非枚举 token） |

B5 是最极端的异常值：一个单元格里装了一整句话而不是一个 token。另外，21 个空值中包含 11 个 LLM 字段，这些字段的重试策略当前完全未定义，在提取过程中可能得不到任何特殊处理。

---

## 推荐方案（中文）

| 序号 | 字段ID | 英文名 | 中文名 |
|---|---|---|---|
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 |

**方案 A — 统一为 H / M / L / N/A 四值枚举；将所有文本描述移至 Notes 列**

强制规定 H（高）、M（中）、L（低）、N/A 为唯一四个有效值。将描述性文本（如 B5 的那句话）移至 Notes 列。填满 21 个空值——优先处理 11 个 LLM 字段，因为它们当前重试策略未定义。

- **优点**：机器可读、可强制类型化、下游切换逻辑可靠、解决了 11 个未定义重试策略
- **缺点**：需要上游 xlsx 修订 + 下游解析器更新；B5 文本被迁移但内容必须保留

> 下游的切换逻辑（`if risk == 'H'`）对 `MEDIUM`（大小写不匹配）和文本条目（完全无匹配）静默失效，导致风险等级路由不可靠。

**方案 B — 非 LLM 字段的空值视为 N/A；LLM 字段保留现有值**

对于 21 个空值：对所有非 LLM 来源类型（COMPUTED/TEMPLATE/SCRAPE/MANUAL）填入 N/A，LLM 空值保持不变（已有独立重试梯度机制处理）。现有 H/M/L/MEDIUM 值不做改动。

- **优点**：最小改动、为非 LLM 字段解决了空值歧义、LLM 重试已有单独机制
- **缺点**：11 个 LLM 字段的风险值仍未定义；LLM 子集仍存在格式混用（H/M/L/MEDIUM/文本）；来源类型处理逻辑不一致

**方案 C — 经 PM/RA 确认后填满所有空值；将 MEDIUM 标准化为 M**

为每个空值填入经 PM/RA 确认的值（H/M/L/N/A，按字段逐一确认）。同步将 `MEDIUM` 规范化为 `M`，并将 B5 文本移至 Notes。

- **优点**：彻底解决、完整规范编码、无未定义重试路径
- **缺点**：需要 PM/RA 对 11 个 LLM 字段 + 10 个非 LLM 字段逐一决策；协调成本最高

---

## Glossary

> **incommensurable**: 不可通约的（不同量纲无法直接比较）
> **format cocktail**: 混合格式（一个列中包含多种互不兼容的格式）
> **canonical**: 权威的、标准化的
> **prose**: 自然语言自由文本
> **switching logic**: 条件分支逻辑（基于枚举值的 if/else 判断）
> **upstream**: 上游（数据源侧，这里指 xlsx 文件）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| format cocktail | 混合格式（一个列中包含多种互不兼容的格式） | format cocktail |
| canonical | 权威的、标准化的 | canonical |
| prose | 自然语言自由文本 | prose |
| switching logic | 条件分支逻辑 | switching logic |
| Hallucination Risk | 幻觉风险等级 | Hallucination Risk |
| upstream | 上游（数据源侧） | upstream |
| retry strategy | 重试策略 | retry strategy |
| enum token | 枚举 token（固定值的枚举成员） | enum token |
