# 04_Fees Extraction 费用提取规范

## 文件意图 / Purpose

本规范定义了 **Alifa Education 职业学院留学生费用数据的提取和计算规则**。
- 用途：提取和计算留学生在职业学院的各项费用（学费、住宿费、生活费等）
- 核心产出：**J7a（首年总费用）**——这是01_Card View Spec中Slot 5a使用的费用字段
- 特点：采用 **混合策略** —— 部分字段由LLM直接提取，部分字段由系统计算得出

---

## 核心概念 / Core Concepts

### 费用字段分类

| 类别 | 字段 | 说明 |
|------|------|------|
| **LLM直接提取** | J2a, J2b, J3, J8, J9 | 大语言模型直接从官网/文档提取 |
| **系统计算** | J9m, J7a, J7b | 由提取的字段计算得出 |

### 汇率支持

| 货币 | 代码 | 说明 |
|------|------|------|
| **人民币** | RMB (¥) | 主要显示货币 |
| **美元** | USD ($) | 换算显示 |
| **泰铢** | THB (฿) | 换算显示 |

---

## 字段索引

| 文件 | 说明 |
|------|------|
| [`field-index.md`](./field-index.md) | 全部费用字段索引（序号 90-98） |

---

## 存储、格式与显示规则 / STORAGE, FORMAT & DISPLAY RULES

### 1. 存储规则 / Storage

| 规则 | 说明 |
|------|------|
| **金额格式** | 所有金额：整数人民币。无小数点，无符号。存储15000，不是"¥15,000/year" |
| **数据库** | 存储纯数字，如 15000 |

### 2. 范围格式 / Ranges

| 规则 | 说明 |
|------|------|
| **格式** | "MIN-MAX" 格式，如 "12000-18000" |
| **解析** | 解析器用连字符(-)分割 |

### 3. 空值处理 / Null

| 响应 | 数据库存储 | 显示 |
|------|-----------|------|
| "未知" | NULL | "Contact institution"（联系院校） |
| "无"（用于J2b） | N/A | 不显示 |
| NULL ≠ 0 | NULL | "Contact institution" |

**重要**：NULL不等于0。0表示免费，NULL表示未知。

### 4. 列表页显示 / Display — Listing Page

在院校列表页每个院校显示两张费用卡：

| 卡片 | 内容 |
|------|------|
| **卡片1：学位项目（Degree Program）** | J2a 学费 + J3 住宿费 + J7a 首年总费用 |
| **卡片2：语言预科（Language Preparation）** | J2b 学费 + J3 住宿费 + J7b 首年总费用（仅当 J2b ≠ N/A 时显示） |
| **页脚** | J9 每餐费用 + J8 缴费方式 + J5 保险（模板值） |

### 5. 货币显示 / Display — Currency

| 规则 | 说明 |
|------|------|
| **主要货币** | ¥15,000/year（人民币始终显示） |
| **切换显示** | $2,083/year（USD）或 ฿75,000/year（THB）——用户选择本国货币 |
| **汇率更新** | 汇率集中存储，**每周更新一次** |

**前端实时转换**：前端根据用户选择，在运行时进行货币转换。

### 6. 餐费逻辑 / Meal Cost Logic

| 步骤 | 字段 | 说明 |
|------|------|------|
| 1 | J9（每餐范围） | 如 10-15 |
| 2 | J9m（计算月餐费） | 12.5 × 3 × 30 = 1,125 |
| 3 | 汇入 J7a/J7b | 月餐费 × 10个月 |

**Fallback规则**：如果 J9 = "未知"，使用 G13（城市生活成本）作为总费用计算的fallback。

**列表页显示**："Campus meals: ¥10-15 per meal (~¥1,125/month)"

### 7. 批处理 / Batch

| 规则 | 说明 |
|------|------|
| **字段** | 4个LLM字段（J2a, J2b, J3, J8, J9）在一次批处理调用中对每个院校提取 |
| **Route** | A: DIRECT —— 全部是数字/枚举，无需翻译 |
| **LLM选择** | 使用最便宜的LLM（这些字段不涉及创意写作，纯数字提取） |

### 8. 验证规则 / Validation

| 字段 | 有效范围 | 说明 |
|------|----------|------|
| J2a（学历学费） | 5,000–80,000 RMB/年 | 学位课程 |
| J2b（语言学费） | 3,000–30,000 RMB/学期或/年 | 语言培训 |
| J3（住宿费） | 500–10,000 RMB/年 | — |
| J9（每餐费用） | 5–30 RMB/餐 | — |
| J5（保险模板） | ~800 RMB/年 | 模板值 |

### 9. 幻觉风险 / Hallucination Risk

| 字段 | 风险等级 | 说明 |
|------|----------|------|
| **J2a** | **H（高）** | LLMs容易编造看似合理的学费数字。**必须使用2个以上LLM交叉验证** |
| J2b | M（中等） | 提供语言预科的院校较少，数据稀疏 |
| J9 | **L（低）** | 校内餐费公开且一致，风险低 |

---

## 术语表 / Glossary

| 术语 | 英文原文 | 中文解释 |
|------|----------|----------|
| **Tuition** | Tuition | 学费 |
| **Accommodation Fee** | Accommodation Fee | 住宿费 |
| **Meal Cost / Board** | Meal Cost / Board | 餐费/伙食费 |
| **Degree Program** | Degree Program | 学位项目（大专/本科） |
| **Language Prep / Chinese Preparation** | Language Preparation | 汉语预科/语言准备课程 |
| **International Bank Wire Transfer** | International Bank Wire Transfer | 国际银行电汇 |
| **Third-Party Payment Platform** | Third-Party Payment Platform | 第三方支付平台（如Flywire） |
| **Flywire** | Flywire | 一个常用的留学缴费平台 |
| **WeChat Pay / Alipay** | WeChat Pay / Alipay | 微信支付/支付宝 |
| **Currency Toggle** | Currency Toggle | 货币切换功能 |
| **Midpoint** | Midpoint | 中间值（如范围10-15的中间值是12.5） |
| **Annualized** | Annualized | 年化，折算为年度费用 |
| **N/A** | Not Applicable | 不适用 |
| **Cross-verify** | Cross-verify | 交叉验证，用多个来源确认数据 |
| **COMPUTED** | Computed Field | 计算字段 |
| **Route A: DIRECT** | Route A: Direct | 直接路由，无需额外处理 |

---

## 与01_Card View Spec的关联

| 字段 | 在01中的角色 | 在04中的定义 | 关联 |
|------|-------------|--------------|------|
| **J7a** | Slot 5a（第一年费用） | 首年总费用（学历），COMPUTED | **01卡片的费用显示直接使用此字段** |
| J9 | 辅助计算 | 每餐费用 | 汇入J9m再汇入J7a |
| J6 | Slot 5b（可负担性标签） | — | J6是独立的区域费用水平字段，与J7a分开 |

---

## 关键计算公式汇总

| 公式 | 说明 |
|------|------|
| J9m = J9_midpoint × 3 × 30 | 每餐中间值 × 每天3餐 × 30天 = 月餐费 |
| J7a = J2a + J3_4人间 + 800 + J9m×10 | 学费 + 4人间住宿 + 保险 + 10个月餐费 |
| J7b = J2b(年化) + J3_4人间 + 800 + J9m×10 | 语言学费 + 住宿 + 保险 + 餐费（仅当J2b≠N/A） |
