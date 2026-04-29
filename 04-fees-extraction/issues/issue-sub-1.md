# COMPUTED Fields Not Broken Down by Tier in Statistics

## Problem

LLM fields in the statistics table are split by Tier (Tier=1: 4 fields, Tier=2: 1 field), but COMPUTED fields show only a total of 3 with no Tier breakdown. In fact J7a and J7b are Tier=1, while J9m is Tier=2. The statistics table at `field-index.md` lines 31–37 does not reflect this distinction, making it harder to assess display priority at a glance.

## Recommended Solutions

**Option A — Add a clarifying note (minimal change)**
Add a footnote below the statistics table: "COMPUTED fields skip LLM batch scheduling; Tier = display priority only." Pros: no structural change, preserves readability. Cons: the Tier distribution is still not visible in the table itself.

**Option B — Add COMPUTED Tier breakdown rows**
Expand the statistics table to include:

| Type | Count |
|------|-------|
| COMPUTED Tier=1 | 2 |
| COMPUTED Tier=2 | 1 |

Pros: completeTier visibility at a glance; aligns with LLM field presentation style. Cons: slightly more complex table.

| seq | Field ID | EN Label | ZH Label |
|-----|----------|----------|----------|
| 094 | J7a | Year 1 Total — Degree Program | 首年总费用（学历） |
| 095 | J7b | Year 1 Total — Language Prep | 首年总费用（语言预科） |
| 098 | J9m | Est Monthly Meal Cost | 预估月餐费 |

## 问题（中文）

统计表中 LLM 字段按 Tier 分组展示（Tier=1: 4 个，Tier=2: 1 个），但 COMPUTED 字段只显示总数 3，未按 Tier 拆分。实际上 J7a 和 J7b 属于 Tier=1，J9m 属于 Tier=2。`field-index.md` 第 31–37 行的统计表没有反映这一区分，查看时无法一目了然地判断各 COMPUTED 字段的展示优先级。

## 推荐方案（中文）

**方案 A — 添加澄清脚注（最小改动）**
在统计表下方加一行注释："COMPUTED 字段不参与 LLM 批量调度；Tier = 展示优先级。" 优点：不改变表结构，保持可读性。缺点：Tier 分布仍不在表中直接可见。

**方案 B — 在统计表中增加 COMPUTED Tier 分组行**
扩展统计表，增加：

| 类型 | 数量 |
|------|-------|
| COMPUTED Tier=1 | 2 |
| COMPUTED Tier=2 | 1 |

优点：Tier 分布一目了然，与 LLM 字段的展示风格对齐。缺点：表结构稍复杂。

---

## Glossary

> **breakdown**: 分解、明细（按类别或组成部分的详细划分）
> **at-a-glance**: 一目了然（扫一眼即可获取信息的状态）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| breakdown | 分解、明细（按类别或组成部分的详细划分） | breakdown |
| at-a-glance | 一目了然（扫一眼即可获取信息的状态） | at-a-glance |
| COMPUTED | 计算字段（由其他字段系统计算派生，非 LLM 直接抽取） | COMPUTED |
| Tier | 优先级层级（本项目中 Tier=1 为最高优先级） | Tier |
