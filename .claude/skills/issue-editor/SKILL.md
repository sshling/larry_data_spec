---
name: issue-editor
description: |
  用于在 D:\ws_larry\docs\data-spec 下新建或修改 issue-sub-*.md 文件时，确保格式正确（中英文双语问题描述 + 字段引用规范）。

  触发场景：
  - 新建或修改 issue-sub-*.md 文件
  - 补充 issue 问题内容

  触发词：issue文件、issue新建、issue修改、issue格式化、issue问题描述、$issue
---

# Issue Editor — data-spec Issue File Format

## 文件设计原则

issue 文件是**双语文档**，服务两类读者，互不依赖：

- **上半部分（英文）** — 给英语读者看：`## Problem` + `## Recommended Solutions`
- **下半部分（中文）** — 给中文读者看：`## 问题（中文）` + `## 推荐方案（中文）`（与英文上半部结构一一对齐）
- **文件底部（双语词表）** — `## Glossary`（中文词汇释义，给中文读者）+ `## 术语与缩写`（英文对照，给英文读者）

**关键约束**：中文读者只看中文部分也能完整理解问题与方案，不需要回头读英文；反之亦然。所以下半部分不是英文的"摘要"，而是一份独立的中文版本。

---

## 文件格式模板

issue 文件必须包含以下六个区块，顺序固定：

```
1. H1 标题
2. ## Problem（英文）
3. ## Recommended Solutions（英文）
4. ## 问题（中文）
5. ## 推荐方案（中文）
6. ## Glossary + ## 术语与缩写（全文件最底部）
```

---

## 1. H1 标题

```markdown
# <简洁标题，英文>
```

---

## 2. ## Problem（英文）

用英文把问题讲清楚。**不限字数，目标是讲清楚**——简单问题一两句话足够，复杂问题可以多段展开。Field ID 直接内联在句子里。

**规则**：
- 只讲问题本身，不讲解决方案
- 涉及字段时，Field ID 在英文里直接写（如 B0、J7a）

---

## 3. ## Recommended Solutions（英文）

列出推荐的解决方案，**最多 3 个**（超过 3 个读者抓不住重点）。每个方案附理由、优缺点。用英文详细展开。

**每个方案格式**：
```
**Option X / 方案X** — <方案标题>
<方案详细描述，包括具体做法、优缺点>
> <引用的问题原句（如有）>
```

**字段引用规范（强制）**：涉及字段时，必须从 `field-index.md` 提取四列信息 inline 表格：

| seq    | Field ID | EN Label | ZH Label |
| ------ | -------- | -------- | -------- |
| <序号> | <字段ID> | <英文名> | <中文名> |

查找路径：
- 02 系列：`docs/data-spec/02-prompt-master-(fixed)/field-index.md`
- 04 系列：`docs/data-spec/04-fees-extraction/field-index.md`
- 06 系列：`docs/data-spec/06-program-taxonomy/field-index.md`（如存在）

field-index 列格式：`| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |`

---

## 4. ## 问题（中文）

用中文讲清楚问题是什么、为什么是问题，与英文 `## Problem` 段对齐。**不限字数，目标是讲清楚**——简单问题一两句，复杂问题可以多段展开。

**规则**：
- 只讲问题本身，不讲解决方案
- 字段 ID（如 B0、J7a）直接内联在中文里
- 不依赖上方英文段：中文读者只看这一段也能理解问题
- 不需要逐字翻译英文，但关键信息、判断、字段含义都要覆盖到

---

## 5. ## 推荐方案（中文）

用中文写出推荐的解决方案，与英文 `## Recommended Solutions` 段一一对应，**最多 3 个**。每个方案要写清做法和优缺点。

**每个方案格式**：
```
**方案 X** — <方案标题>
<具体做法、优缺点>
```

**规则**：
- 方案数量、编号、核心结论与上方英文方案一一对齐（English `Option A` ↔ 中文 `方案 A`）
- 不需要逐字翻译，但核心做法、优缺点、判断不能漏
- 中文读者关掉英文部分仍然能做决策

---

## 6. ## Glossary + ## 术语与缩写（全文件最底部）

先写 Glossary（中文词汇释义，给中文读者），再写术语与缩写（英文对照，给英文读者），两节紧邻放置：

```markdown
## Glossary

> **<词汇1>**: <中文释义>
> **<词汇2>**: <中文释义>

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| <词汇1> | <中文解释> | <英文原文> |
| <词汇2> | <中文解释> | <英文原文> |
```

**Glossary 收录标准**：
- 只收录超 CET-4 词汇（如 incommensurable、breakdown、routing signal）
- 不收录 CET-4 范围内词汇（如 field、data、value、number）
- 短语（2+ 词）整体收录（如 weighting scheme、routing signal）
- 缩写（如 COMPUTED、CFCRS、TVET）整体收录

---

## 示例结构

```markdown
# B0 — Quality Rating Formula Undefined

## Problem

B0 (comprehensive quality rating, 1–5 stars) is a COMPUTED field derived from B0 = f(B1, B4, B5), but the three source fields use incompatible units — how should the formula map them to a 1–5 star output?

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 12 | B0 | Comprehensive Quality Rating | 综合质量评级 |
| 13 | B1 | Double High Plan | 双高计划 |
| 15 | B4 | Provincial Demonstration School | 省级示范校 |
| 16 | B5 | Upgrade Rate | 升学率 |

The three fields are incommensurable: an enum (Double High level 1/2/3), a binary flag (Provincial yes/no), and a percentage (0–100).

**Option A — Confirm formula via PM/RA, write to 01-scoring.md**
PM/RA confirms dimension weights and 1–5 star thresholds. Formula documented in `requirements/10-domain/01-scoring.md`. Pros: single source of truth, future-proof. Cons: requires PM decision before implementation.

**Option B — Leave field file blank, defer to later**
Do not fill in Prompt or Cross-Validation column yet. Pros: no rework if PM changes mind. Cons: B0 remains unimplementable, blocks downstream scheduling logic.

## 问题（中文）

B0 是一个计算字段（COMPUTED），输出 1–5 星的综合质量评级，公式上由 B1、B4、B5 三个字段派生而来。问题在于这三个源字段量纲不可通约：B1 是枚举值（双高 1 / 2 / 3 级）、B4 是布尔标志（省级示范校 是 / 否）、B5 是百分比（升学率 0–100）。三种量纲既不能直接相加也不能简单加权平均，并且 1–5 星的阈值也没有定义，后端拿不到可执行的公式。

## 推荐方案（中文）

**方案 A — 由 PM/RA 确认公式，写入 `requirements/10-domain/01-scoring.md`**
让 PM/RA 先确认各维度的权重方案以及 1–5 星各档的阈值，把完整公式写进评分规则文档。优点是单一数据源、可追溯，未来调权重也只改一处；缺点是必须等 PM 决策后才能实施。

**方案 B — 字段文件留空，暂缓**
B0 的 Prompt 列和 Cross-Validation 列暂时不填，等 PM 决策后再补。优点是避免方案变动导致返工；缺点是 B0 短期内无法实现，会阻塞下游调度逻辑。

---

## Glossary

> **incommensurable**: 不可通约的（不同量纲无法直接比较）
> **weighting scheme**: 权重方案（多维度合并时各维度相对重要性的分配方法）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| incommensurable | 不可通约的（不同量纲无法直接比较） | incommensurable |
| weighting scheme | 权重方案（多维度合并时各维度相对重要性的分配方法） | weighting scheme |
| COMPUTED | 计算字段（由其他字段派生，非 LLM 直抽） | COMPUTED |
```

---

## 已有文件的处理

- 已有 issue 文件格式不正确的，用本 skill 重新格式化
- **修改 = 直接覆写整文件**，不追加、不在末尾拼接内容
- 每次修改时检查六个区块是否齐全
- 不改变文件编号（`issue-sub-{N}.md`）
- 旧文件如果只有 `## 问题解释` 单段中文，重写时拆成 `## 问题（中文）` + `## 推荐方案（中文）` 两段

---

## 工作方式

新建或修改 issue 时，如果对问题本身理解不充分——比如字段含义不明、方案是否合理拿不准、场景背景缺失——**先与用户确认再下笔**，不要直接输出半懂的内容。多一轮交互比写一份偏离问题的 issue 文件成本低得多。