# 费用字段索引

> 本目录收录 8 个费用字段（J 系列）的完整逐字段明细。
>
> 字段身份（中英文名 / Tier / Source）以 [`../02-prompt-master-(fixed)/field-index.md`](../02-prompt-master-(fixed)/field-index.md) 为 SSOT；本目录不重定义字段名。

---

## LLM 提取字段（Route A: DIRECT）

| 序号 | 字段ID | 中文名 | 英文名 | Tier | 幻觉风险 | 验证规则 | 字段文件 |
|---|---|---|---|---|---|---|---|
| 090 | J2a | 学历教育学费 | Degree Program Tuition | 1 | H（高） | Single integer or "未知" | [`field-090-j2a-degree-program-tuition.md`](./field-090-j2a-degree-program-tuition.md) |
| 091 | J2b | 汉语培训学费 | Language Program Tuition | 1 | M（中等） | N\|period or "无" or "未知" | [`field-091-j2b-language-program-tuition.md`](./field-091-j2b-language-program-tuition.md) |
| 092 | J3 | 住宿费 | Accommodation Fee | 1 | M（中等） | type:price,... or range or single | [`field-092-j3-accommodation-fee.md`](./field-092-j3-accommodation-fee.md) |
| 096 | J8 | 缴费方式 | Payment Methods | 1 | M（中等） | Comma-sep integers | [`field-096-j8-payment-methods.md`](./field-096-j8-payment-methods.md) |
| 097 | J9 | 平均餐费 | Average Meal Cost | 2 | L（低） | Range or "未知" | [`field-097-j9-average-meal-cost.md`](./field-097-j9-average-meal-cost.md) |

## 系统计算字段（COMPUTED）

| 序号 | 字段ID | 中文名 | 英文名 | Tier | 计算公式 | 字段文件 |
|---|---|---|---|---|---|---|
| 094 | J7a | 首年总费用（学历） | Year 1 Total — Degree Program | 1 | J2a + J3 + J5 + J9m×10 | [`field-094-j7a-year1-total-degree.md`](./field-094-j7a-year1-total-degree.md) |
| 095 | J7b | 首年总费用（语言预科） | Year 1 Total — Language Prep | 1 | J2b(年化) + J3 + J5 + J9m×10 | [`field-095-j7b-year1-total-language.md`](./field-095-j7b-year1-total-language.md) |
| 098 | J9m | 预估月餐费 | Est Monthly Meal Cost | 2 | J9 midpoint × 3 × 30 | [`field-098-j9m-monthly-meal-cost.md`](./field-098-j9m-monthly-meal-cost.md) |

## 统计

| 类型 | 数量 |
|------|------|
| 总字段数 | 8 |
| LLM 字段 | 5 |
| LLM Tier=1 | 4 |
| LLM Tier=2 | 1 |
| LLM Tier=NULL | 0 |
| COMPUTED 字段 | 3 |

## 相关文档

- 费用计算逻辑（总文件）：[`./fees-extraction.md`](./fees-extraction.md)
- 全部 109 字段索引（SSOT）：[`../02-prompt-master-(fixed)/field-index.md`](../02-prompt-master-(fixed)/field-index.md)
