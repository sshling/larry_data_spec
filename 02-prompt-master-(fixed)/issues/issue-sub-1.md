# B0 — Quality Rating Formula Undefined

## Problem

B0 (Comprehensive Quality Rating, 1–5 stars) is a COMPUTED field defined as B0 = f(B1, B4, B5). The three source fields are incommensurable:

| seq | Field ID | EN Label | ZH Label |
|-----|----------|----------|----------|
| 12 | B0 | Comprehensive Quality Rating | 综合质量评级 |
| 13 | B1 | Double High Plan | 双高计划 |
| 15 | B4 | Provincial Demonstration School | 省级示范校 |
| 16 | B5 | Upgrade Rate | 升学率 |

- B1: enum (Double High level 1 / 2 / 3)
- B4: binary flag (Provincial yes / no)
- B5: percentage (Upgrade Rate 0–100)

There is no defined weighting scheme to combine these three dimensions, and no threshold table to map the result to 1–5 stars. The Cross-Validation column in `field-012-b0.md` only says "Depends on B1,B4,B5" with no concrete formula.

Without a defined formula:
- The backend cannot implement B0 computation
- The frontend cannot render the rating
- LLM scheduling priority (which depends on B0 Tier and score) is equally undefined

## Recommended Solutions

**Option A — Confirm formula via PM/RA, write to scoring doc**
PM/RA confirms dimension weights and 1–5 star thresholds. Formula documented in `requirements/10-domain/01-scoring.md`. `field-012-b0.md` references that file rather than repeating the formula inline.
Pros: single source of truth, future-proof for weight adjustments. Cons: requires PM decision before implementation can begin.

**Option B — Leave field file blank, defer to later**
Do not fill in Prompt or Cross-Validation column yet. Pros: no rework if PM changes mind. Cons: B0 remains unimplementable; blocks downstream scheduling and display logic.

## 问题（中文）

B0（综合质量评级，1–5 星）是一个计算字段（COMPUTED），公式定义为 B0 = f(B1, B4, B5)。但三个源字段量纲不可通约：
- B1（双高计划）：枚举值（双高 1 级 / 2 级 / 3 级）
- B4（省级示范校）：二元标志（是 / 否）
- B5（升学率）：百分比（0–100）

既没有权重方案将三个维度合并，也没有 1–5 星阈值表把结果映射为具体星级。`field-012-b0.md` 的 Cross-Validation 列只写了"Depends on B1,B4,B5"，没有具体公式。

没有可执行的公式：
- 后端无法实现 B0 计算
- 前端无法渲染评分
- 依赖 B0 Tier 和评分的 LLM 调度优先级同样无法确定

## 推荐方案（中文）

**方案 A — 由 PM/RA 确认公式，写入评分文档**
让 PM/RA 确认各维度权重和 1–5 星阈值，写入 `requirements/10-domain/01-scoring.md`。`field-012-b0.md` 的 Prompt 列引用该文档，而非内联公式。优点：单一数据源，权重调整时只改一处；缺点：必须等 PM 决策后才能实施。

**方案 B — 字段文件留空，暂缓**
B0 的 Prompt 列和 Cross-Validation 列暂时不填，等 PM 决策后再补。优点：避免方案变动导致返工；缺点：B0 短期无法实现，阻塞下游调度和展示逻辑。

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
| B0 | 综合质量评级（1–5 星，院校卡片核心展示指标） | B0 |
| B1 | 双高计划（枚举 1/2/3 级） | B1 |
| B4 | 省级示范校（二元标志） | B4 |
| B5 | 升学率（百分比 0–100） | B5 |