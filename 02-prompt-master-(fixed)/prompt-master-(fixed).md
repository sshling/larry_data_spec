# 02_Prompt Master (FIXED) 提示词模板

## 文件意图 / Purpose

本规范是 **Alifa Education 职业学院数据提取的提示词模板（Prompt Master）**。
- 用途：为 LLM（大语言模型）数据提取提供标准化的提示词模板
- 目标：通过统一的中文提示词，从各数据源（院校官网、教育部数据库、LLM等）提取结构化数据
- 覆盖范围：1,554所职业学院的完整字段提取

---

## 核心概念 / Core Concepts

### 数据来源类型 / Source Types

| 来源类型 | 说明 | 示例 |
|----------|------|------|
| **LLM** | 通过大语言模型提取 | A1（英文校名）、E1（招生状态） |
| **DATABASE** | 直接从数据库获取，不走LLM | A2（中文校名）、A4（院校代码）、G1（省份） |
| **COMPUTED** | 由系统计算生成 | B0（质量评级）、G5（地理坐标） |
| **SCRAPE** | 网页爬取 | A10（Logo）、M4（社交媒体） |
| **MANUAL** | 人工录入 | E5（奖学金）、K10（数据年份） |
| **TEMPLATE** | 模板填充 | E4（签证类型）、F4（申请材料） |

### Tier（提取层级）

| Tier值 | 含义 | 说明 |
|--------|------|------|
| **1** | 最高优先级 | 核心字段，优先提取，1,554所院校都需要 |
| **2** | 中优先级 | 重要字段，但可延后 |
| **3** | 低优先级 | 可选字段 |

### Hallucination Risk（幻觉风险）

| 风险等级 | 英文原文 | 含义 |
|----------|----------|------|
| **H** | High Risk | LLM容易产生幻觉，可能生成虚假信息 |
| **M** | Medium Risk | 中等风险，部分情况下可能出错 |
| **L** | Low Risk | 风险较低 |

### Cross-Validation（交叉验证）

用于验证字段之间的一致性。例如：如果 A5（办学层次）= 2（职业本科），则 C9 必须是 2 或 3。

---

## 字段索引

> 02 + 04 = 全部 109 个字段

| 文件 | 说明 |
|------|------|
| [`field-index.md`](./field-index.md) | 02 系列字段索引（101字段，序号1-101） |
| [`sub-1-tier-null.md`](./sub-1-tier-null.md) | Tier 为 NULL 的 17 个字段（12 LLM + 4 COMPUTED + 1 SCRAPE） |
| [`../04-fees-extraction/fees-extraction.md`](../04-fees-extraction/fees-extraction.md) | 04 费用提取规范（补充 02，共 8 个费用字段） |
| [`../04-fees-extraction/field-index.md`](../04-fees-extraction/field-index.md) | 费用字段索引（序号 90-98） |

---

## 术语表 / Glossary

| 术语 | 英文原文 | 中文解释 |
|------|----------|----------|
| **Prompt** | Prompt | 提示词，给LLM的指令 |
| **Hallucination** | Hallucination | 幻觉，指LLM生成虚假信息 |
| **Cross-Validation** | Cross-Validation | 交叉验证，验证字段间一致性 |
| **Double High / 双高** | Double High Plan | 中国高水平高职学校和专业建设计划 |
| **Zhuanben / 专升本** | 专升本 | 专科升本科的考试/通道 |
| **TVET** | TVET | 技术与职业教育培训 |
| **Luban Workshop / 鲁班工坊** | 鲁班工坊 | 中国职业教育的国际合作项目 |
| **订单班/冠名班** | Employer-Sponsored Classes | 校企合作定制培养班级 |
| **双师型教师** | Industry-Experienced Faculty | 同时具有教师资格和行业实践经验的教师 |
| **HSK** | HSK (Hanyu Shuiping Kaoshi) | 汉语水平考试 |
| **X1/X2 Visa** | X1/X2 Visa | 中国学习签证（X1长期>180天，X2短期≤180天） |
