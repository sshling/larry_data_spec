# J6 Orphan — xlsx Data in 02, Cross-Referenced from 04 field-index

## Problem

J6 (Regional Cost Level) is a Tier 1 LLM field whose authoritative xlsx data resides in the 02 series at row 122, not in the 04 Fees Extraction xlsx. However, the 04 `field-index.md` includes J6 as a row in its LLM extraction table and links it cross-directory to `../02-prompt-master-(fixed)/field-093-j6.md`. This creates two problems:

1. **Count mismatch**: The statistics section of 04 `field-index.md` states "total=8, LLM=5" (J6 excluded from counts), yet the LLM table visually renders 6 rows including J6. A reader cannot reconcile the numbers.
2. **SSOT ambiguity**: The 04 xlsx contains exactly 8 native fee fields (J2a, J2b, J3, J7a, J7b, J8, J9, J9m). J6 is not among them. Listing J6 in 04 `field-index.md` implies it belongs to the 04 series, which it does not.

Additionally, the hallucination risk for J6 was previously recorded as "L (Low)" in the derived md, but the authoritative 02 xlsx specifies "MEDIUM" — this secondary error has already been corrected.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 093 | J6 | Regional Cost Level | 区域费用水平 |

J6 belongs to the 02 series per SSOT; the 02 `field-index.md` already registers it at seq 093, row 122, and the authoritative field file `field-093-j6.md` lives in the 02 directory.

**Option A — Remove J6 from 04 field-index.md (Recommended)**
Delete the J6 row from the LLM extraction table in `04-fees-extraction/field-index.md`. The statistics then become self-consistent: 8 native fields, 5 LLM fields (J2a, J2b, J3, J8, J9 — J6 is not a 04-native field). The 02 `field-index.md` continues to cover J6 as-is. Pros: eliminates SSOT ambiguity, resolves the count mismatch, no cross-directory linking needed. Cons: none significant.

**Option B — Keep J6 with explicit cross-ref annotation and corrected stats**
Retain the J6 row in 04 `field-index.md` but annotate it clearly as "[cross-ref from 02]" and update the statistics to "8 native + 1 cross-ref from 02". This documents the relationship explicitly. Pros: shows the full scope of fee fields in one view. Cons: violates the "one series, one xlsx" SSOT principle; the preamble already claims "8 fee fields" which would become misleading if a 9th appears.

**Option C — Request data team to move J6 into 04 xlsx**
Ask the data team to relocate J6 from the 02 xlsx to the 04 xlsx so it is natively owned by the Fees series. Not feasible: xlsx source files are read-only by policy, and even if feasible it would require reauthoring the upstream data contract.

## 问题（中文）

J6（区域费用水平）是一个 Tier 1 的 LLM 抽取字段，其权威数据实际位于 02 系列的 xlsx 第 122 行，而不在 04_Fees Extraction.xlsx 中。但 04 `field-index.md` 的 LLM 提取字段表中却列出了 J6，并通过跨目录链接指向 `../02-prompt-master-(fixed)/field-093-j6.md`。这产生了两个问题：

1. **数字不一致**：04 `field-index.md` 的统计区写明"总字段数=8，LLM 字段=5"（J6 不计入），但 LLM 表格实际渲染了 6 行（含 J6）。读者无法对上数字。
2. **SSOT 归属不清**：04 xlsx 包含 8 个原生费用字段（J2a、J2b、J3、J7a、J7b、J8、J9、J9m），J6 不在其中。在 04 `field-index.md` 中列出 J6 会造成该字段属于 04 系列的误解。

此外，J6 的幻觉风险在派生 md 中曾被记为"L（低）"，但权威 02 xlsx 标注为"M（中等）"——该派生错误已修正。

## 推荐方案（中文）

J6 归属于 02 系列（SSOT）；02 `field-index.md` 已将其正确注册在 seq 093（第 122 行），权威字段文件 `field-093-j6.md` 也位于 02 目录。

**方案 A — 从 04 field-index.md 中删除 J6 行（推荐）**
从 `04-fees-extraction/field-index.md` 的 LLM 提取字段表中删除 J6 行。统计数字随之自洽：8 个原生字段，5 个 LLM 字段（J2a、J2b、J3、J8、J9 — J6 非 04 原生）。02 `field-index.md` 继续正常覆盖 J6。优点：消除 SSOT 歧义，解决数字不一致问题，无需跨目录引用；缺点：无。

**方案 B — 保留 J6 并标注跨引用来源，修正统计数字**
保留 04 `field-index.md` 中的 J6 行，但明确标注为"[cross-ref from 02]"，并将统计更新为"原生 8 个 + 跨引用 1 个（来自 02）"。优点：在一张表中展示费用字段全貌；缺点：违背"一个 series 对应一个 xlsx"的 SSOT 原则；前言已写"8 个费用字段"，若出现第 9 个则前言失实。

**方案 C — 请求数据团队将 J6 移入 04 xlsx**
让数据团队把 J6 从 02 xlsx 迁移到 04 xlsx，使其成为 04 系列原生字段。不可行：xlsx 源文件按规范只读；即便可行，也需要重新修订上游数据契约。

---

## Solution

> **Resolved via**: `issues/issue-sub-8.md`

**方案 A 采纳**：从 `04-fees-extraction/field-index.md` LLM 提取字段表中删除 J6 行。J6 的权威数据仍在 `02-prompt-master-(fixed)/field-093-j6.md`，不在 04 系列维护范围。删除后 04 统计表与表格行数均为 5，自洽。

---

## Glossary

> **orphan**: an entry that references data not natively belonging to its own directory or series
> **cross-referenced**: linking to content that resides in another directory or series
> **preamble**: the introductory section at the top of a document providing an overview
> **derived**: generated from an upstream data source (e.g., field-index.md derived from its series xlsx)
> **self-consistent**: internally consistent — all parts of a document agree with each other with no contradictions

## 术语与缩写

| 原文 | 类型 | 中文释义 |
|---|---|---|
| orphan | 难词 | 孤立条目（数据不属于该目录但被引用） |
| cross-referenced | 短语 | 交叉引用（引用另一目录中的内容） |
| preamble | 难词 | 前言、导语（文档开头的概述段落） |
| derived | 难词 | 派生的（从上游数据源生成的文件） |
| self-consistent | 短语 | 自洽的（文档各部分相互一致，无矛盾） |
| SSOT | 缩写 | Single Source of Truth，单一数据源 |
| LLM | 缩写 | Large Language Model，LLM 抽取字段（非直采、非计算） |
| COMPUTED | 缩写 | 计算字段（由其他字段派生，非 LLM 直抽） |

> src: 04R122