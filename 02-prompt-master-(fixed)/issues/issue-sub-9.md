# F2 — Ambiguous Date-or-text Format, No ISO 8601 Enforcement

## Problem

F2 (Application Deadline) specifies an Expected Format of "Date or text", but the Prompt only requires an English answer without mandating ISO 8601 or any structured date pattern. This allows three mutually incompatible return types from the LLM:

| Return type | Example | Frontend sortable? |
|---|---|---|
| Month Day | `June 30` | No — requires parsing natural language |
| ISO 8601 | `2026-06-30` | Yes — lexicographic sort works |
| Free text | `before fall semester` | No — no parsing possible |

The backend has no validation anchor: any string passes through even if it carries zero date information. Frontend cannot implement a consistent date display when the same field arrives as a month-name string, an ISO string, or prose. Analytics queries filtering by F2 date range would silently miss non-ISO values.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 48 | F2 | Application Deadline | 报名截止日期 |

**Option A — Two-column split: `f2_date` (ISO 8601) + `f2_note` (free-text fallback)**

Split F2 into two database columns: `f2_date DATE NULL` storing ISO 8601 and `f2_note TEXT NULL` storing non-date free-text answers like "before fall semester". Update the xlsx Expected Format and Prompt to specify that the date portion must use ISO 8601. Frontend renders `f2_date` when present; falls back to `f2_note` when date is NULL.

- **Pros**: Clean separation, fully sortable, validation enforceable, zero ambiguity.
- **Cons**: Schema migration needed; xlsx and prompt must be updated in sync.

> The suggested direction from the original issue also proposes this approach.

**Option B — Enforce ISO 8601 only, reject free-text answers**

Change the xlsx Expected Format and Prompt to require ISO 8601 exclusively. Any answer that cannot be parsed as a date is flagged as an extraction failure and returned to the LLM for correction. Non-date answers like "before fall semester" are rejected rather than stored.

- **Pros**: Single format, maximum frontend consistency, simplest validation logic.
- **Cons**: Loses information for cases that genuinely have no date; may require multiple LLM retry cycles for ambiguous cases.

**Option C — Keep single field, document format diversity as a frontend responsibility**

Retain a single `f2` column with no format enforcement. Document that the field may contain Month Day, ISO 8601, or free-text and that frontend must handle all three display cases. Add a computed `f2_sortable` column (extracted from `f2` via backend post-processing) for analytics use only.

- **Pros**: No schema change, no xlsx/prompt rework.
- **Cons**: Frontend bears all display complexity; analytics remains fragile; no validation possible at ingest layer.

## 问题（中文）

F2（报名截止日期）的 Expected Format 标注为"Date or text"（日期或文本），但 Prompt 仅要求英文回答，未指定 ISO 8601 或任何结构化日期格式。这导致 LLM 可能返回三种互不兼容的日期表达：

| 返回类型 | 示例 | 前端可排序？ |
|---|---|---|
| 月日格式 | `June 30` | 否 — 需要解析自然语言 |
| ISO 8601 | `2026-06-30` | 是 — 字典序即可排序 |
| 自由文本 | `before fall semester` | 否 — 无法解析 |

后端缺乏验证锚点：任意字符串都能通过，即使它完全不包含日期信息。同一个字段可能混杂月名字符串、ISO 字符串和自然语言散文，前端无法实现一致的日期展示。按 F2 日期范围过滤的分析查询也会静默漏掉非 ISO 格式的值。

## 推荐方案（中文）

**方案 A — 双列拆分：`f2_date`（ISO 8601）+ `f2_note`（自由文本备用）**

将 F2 拆为两个数据库列：`f2_date DATE NULL` 存储 ISO 8601 格式日期，`f2_note TEXT NULL` 存储"before fall semester"等非日期自由文本。同步更新 xlsx 的 Expected Format 和 Prompt，要求日期部分必须使用 ISO 8601。前端优先显示 `f2_date`；日期为空时回退到 `f2_note`。

- **优点**：列分离清晰，完全可排序，验证可执行，无歧义。
- **缺点**：需要数据库迁移；xlsx 和 Prompt 必须同步更新。

**方案 B — 强制 ISO 8601，拒收自由文本答案**

将 xlsx 的 Expected Format 和 Prompt 改为强制要求 ISO 8601 格式。任何无法解析为日期的回答均标记为提取失败，退回 LLM 重新纠正。"before fall semester"等非日期答案直接拒绝而非存储。

- **优点**：单一格式，前端一致性最高，验证逻辑最简单。
- **缺点**：丢失确实无日期场景的信息；边缘情况下可能需要多次 LLM 重试。

**方案 C — 保持单列，格式多样性由前端自行处理**

维持单一 `f2` 列，不做格式强制。在文档中说明该字段可能包含月日、ISO 8601 或自由文本三种形式，前端负责处理三种展示场景。额外添加一个计算列 `f2_sortable`（由后端从 `f2` 提取），仅供分析用途。

- **优点**：无需改 schema，无需改动 xlsx 和 Prompt。
- **缺点**：前端承担全部展示复杂性；分析查询仍脆弱；摄入层无验证能力。

---

## Glossary

> **lexicographic sort**: 字典序排序（按字符编码顺序排列字符串，ISO 8601 日期字符串可直接通过字典序实现时间排序）
> **prose**: 自然语言自由文本（非结构化的日常语言表达）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| ISO 8601 | 国际标准日期格式（YYYY-MM-DD） | ISO 8601 |
| lexicographic sort | 字典序排序（按字符编码顺序排列字符串） | lexicographic sort |
| prose | 自然语言自由文本（非结构化的日常语言） | prose |
| two-column split | 双列拆分（将一个字段拆为两个独立子字段） | two-column split |
| free-text fallback | 自由文本备用值（结构化数据不可用时回退到文本） | free-text fallback |
