# Hallucination Risk Encoding Inconsistency (Cross-Series)

## Problem

The Hallucination Risk column uses incompatible encodings between the 02 and 04 series. Series 04 uses a clean four-value encoding (`H/M/L/N/A`). Series 02 uses a mixed format with `H/M/L/MEDIUM/N/A/null` plus one prose entry (B5). In addition, section heading names diverge: 04 field files use `## Hall.` while 02 field files use `## Hallucination Risk`.

The three MEDIUM entries — D8, J6, and L6 — fail downstream switching logic that tests `if risk == 'M'` (case-sensitive comparison); `MEDIUM` does not match `'M'`, so those three fields silently bypass retry handling.

| seq | Field ID | EN Label | ZH Label | Source | Hallucination Risk |
|---|---|---|---|---|---|
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | LLM | MEDIUM |
| 93 | J6 | Regional Cost Level | 区域费用水平 | LLM | MEDIUM |
| 89 | L6 | International Quality Marks | 国际质量认证 | LLM | MEDIUM |
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 | LLM | prose entry |

The 21 null cells in the 02 series include 11 LLM fields whose retry strategy is undefined, meaning those fields may receive no special handling at all when extraction fails.

## Recommended Solutions

**Option A — Standardize 02 to match 04 encoding (H/M/L/N/A)**

Convert all three `MEDIUM` tokens to `M`. Move the B5 prose entry to the Notes column. Rename `## Hallucination Risk` headings to `## Hall.` in all 02 field files. Leave null cells as `N/A` for non-LLM source types (DATABASE / COMPUTED / TEMPLATE / SCRAPE / MANUAL); fill nulls for the 11 LLM fields with a risk level derived from their Tier (Tier 1 → H, Tier 2 → M, Tier 3 → L).

Pros: fully consistent across both series; downstream switching logic works without modification; aligns with the cleaner 04 convention that was designed later. Cons: requires touching ~101 field files to rename section headings; null-filling for 11 LLM fields requires Tier backfill first.

> The 04 series was designed after 02 and uses the clean encoding by deliberate choice. Aligning 02 to 04 preserves the more intentional design.

**Option B — Introduce a translation layer in the pipeline instead**

Keep the 02 xlsx values unchanged. Add a normalization step in the data-ingestion pipeline that maps `MEDIUM` → `M` and strips prose entries before they reach switching logic. Keep `## Hallucination Risk` headings as-is in 02.

Pros: no md-file churn; works immediately without backfilling Tiers. Cons: the translation rule is invisible to anyone reading the field files; future readers of 02 field files will still see `MEDIUM` and be confused; the root inconsistency is never resolved at the source.

**Option C — Keep both series as-is, document the difference**

Accept that 02 and 04 use different encodings. Document the mapping clearly in `summary-data-contract.md` and add explicit `MEDIUM` handling in all downstream switching logic.

Pros: no migration work. Cons: the inconsistency persists; the three MEDIUM fields remain silently unroutable in risk-based retry logic; documentation rot risk.

---

## 问题（中文）

Hallucination Risk 列在 02 和 04 两个 series 之间使用了互不兼容的编码。04 series 使用干净的四值编码（`H/M/L/N/A`）。02 series 使用混合格式，包含 `H/M/L/MEDIUM/N/A/null`，外加一个自由文本条目（B5）。此外，章节标题名称也不同：04 的字段文件使用 `## Hall.`，而 02 的字段文件使用 `## Hallucination Risk`。

三个 `MEDIUM` 条目——D8、J6 和 L6——无法通过下游的条件分支逻辑（case-sensitive 比较 `if risk == 'M'`）；`MEDIUM` 不等于 `'M'`，因此这三个字段在重试处理中被静默绕过。

| 序号 | 字段ID | 英文名 | 中文名 | Source | Hallucination Risk |
|---|---|---|---|---|---|
| 32 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | LLM | MEDIUM |
| 93 | J6 | Regional Cost Level | 区域费用水平 | LLM | MEDIUM |
| 89 | L6 | International Quality Marks | 国际质量认证 | LLM | MEDIUM |
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 | LLM | prose entry |

02 series 中 21 个空值单元格包含 11 个 LLM 字段，这些字段的重试策略未定义，意味着提取失败时可能得不到任何特殊处理。

## 推荐方案（中文）

**方案 A — 将 02 统一为 04 的编码规范（H/M/L/N/A）**

将所有三个 `MEDIUM` 标记转换为 `M`。将 B5 的自由文本条目移至 Notes 列。将所有 02 字段文件中的 `## Hallucination Risk` 标题改名为 `## Hall.`。非 LLM 源类型（DATABASE / COMPUTED / TEMPLATE / SCRAPE / MANUAL）的空值单元格保留为 `N/A`；11 个 LLM 字段的空值根据其 Tier 填充（Tier 1 → H，Tier 2 → M，Tier 3 → L）。

优点：两个 series 完全一致；下游条件分支逻辑无需修改即可工作；与后期设计的更规范的 04 规范对齐。缺点：需要修改约 101 个字段文件来重命名章节标题；为 11 个 LLM 字段填充空值需要先完成 Tier 回填。

> 04 series 是后期设计的，使用干净编码是有意为之。将 02 向 04 对齐可以保留更规范的设计。

**方案 B — 在管道中引入翻译层而非修改源数据**

保持 02 xlsx 值不变。在数据摄入管道中添加规范化步骤，将 `MEDIUM` 映射为 `M`，并在进入条件分支逻辑前剥离自由文本条目。保持 02 中的 `## Hallucination Risk` 标题不变。

优点：无需大规模修改 md 文件；立即生效，无需先完成 Tier 回填。缺点：翻译规则对阅读字段文件的人不可见；未来阅读 02 字段文件的人仍会看到 `MEDIUM` 并产生困惑；根源性问题从未在源头解决。

**方案 C — 保持两个 series 不变，记录差异**

接受 02 和 04 使用不同编码。在 `summary-data-contract.md` 中清楚记录映射关系，并在所有下游条件分支逻辑中显式添加对 `MEDIUM` 的处理。

优点：无需迁移工作。缺点：不一致性持续存在；三个 MEDIUM 字段在基于风险的重试逻辑中仍然被静默绕过；文档过期风险。

---

## Glossary

> **Hallucination Risk**: 字段元数据属性，表示 LLM 提取值被杜撰的可能性（H = 高，M = 中，L = 低，N/A = 不适用）
> **encoding**: 用于表示风险级别的符号值集合
> **prose entry**: 字段中应使用离散标记却使用了自由文本句子——例如写 "MEDIUM — some colleges publish prominently" 而非只写 "M"
> **cross-series inconsistency**: 两个共享同一字段定义框架的相关 series 之间的 schema 约定分歧
> **switching logic**: 基于枚举值进行行为路由的条件分支（如 `if risk == 'H' do_something`）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| Hallucination Risk | 幻觉风险等级（LLM 提取字段的元数据，表示值被虚构的可能性） | Hallucination Risk |
| encoding | 编码方式（用哪些符号表示哪些风险级别） | encoding |
| prose entry | 自由文本条目（用自然语言描述而非固定编码） | prose entry |
| cross-series inconsistency | 跨 series 规范不一致（两个相关 series 在 schema 约定上的分歧） | cross-series inconsistency |
| switching logic | 条件分支逻辑（基于枚举值进行路由判断） | switching logic |
| MEDIUM | 非标准风险等级值（应为 M） | MEDIUM |
| N/A | 不适用（无风险或非 LLM 字段） | N/A |
| Hall. | Hallucination Risk 的缩写形式（04 series 采用） | Hall. |
| Hallucination Risk | 幻觉风险（02 series 使用的完整标题） | Hallucination Risk |
