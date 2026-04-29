# 08_CN-EN System Prompt 中英数据提取指南

## 文件意图 / Purpose

本指南定义了 **中国LLM（KIMI/Yuanbao/Huida）数据提取的系统提示词架构**。
- 面向对象：中国工程团队，使用KIMI/Yuanbao/Haida进行数据提取
- 核心理念：混合架构——利用中国LLM准确的中文知识 + Claude/GPT-4的专业英文翻译
- 解决问题：避免"中式英语"（Chinglish），如"school-enterprise cooperation"应为"industry-education integration"

---

## 三路由架构 / THREE-ROUTE ARCHITECTURE

### 为什么需要三种路由？

中国LLM（KIMI/Yuanbao/Huida）主要基于中文数据训练，中文能力优秀，但英文输出质量参差不齐：

| 内容类型 | 特点 | 最佳路由 |
|----------|------|----------|
| 数字、URL、枚举 | 语言无关，"1999"任何语言都是"1999" | Route A |
| 短结构化文本 | 嵌入术语提示后可输出尚可的英文 | Route B |
| 长描述性文本 | 容易产生Chinglish，必须先收集中文再专业翻译 | Route C |

---

## ROUTE A: DIRECT（直接路由）

### 基本信息

| 属性 | 值 |
|------|---|
| **字段数量** | 38个字段 |
| **标记颜色** | 蓝色 |
| **适用内容** | 数字、枚举、是/否、URL、邮箱、电话号码 |

### 工作原理

- **输入**：中文提示词
- **输出**：语言无关的响应（仅是数字或URL）
- **示例**："请问该校有多少留学生？" → "156"
- **翻译需求**：**无需翻译**，响应直接存入数据库

### 质量检查

| 检查项 | 说明 |
|--------|------|
| 枚举响应 | 所有值在预期范围内 |
| URL格式 | 有效的http/https格式 |
| "未知"转换 | 在数据库中转换为"Unknown" |

### 系统提示词

```
你是中国职业教育数据助手。请按指定格式回答问题。
如不确定回答"未知"。数字类只返回数字。选项类只返回编号。
```

---

## ROUTE B: EN-SHORT（英文短文本路由）

### 基本信息

| 属性 | 值 |
|------|---|
| **字段数量** | 21个字段 |
| **标记颜色** | 黄色 |
| **适用内容** | 短事实文本、结构化管道分隔文本、名称、地点 |

### 工作原理

- **输入**：中文提示词 + 嵌入英文术语提示
- **输出**：英文
- **核心原则**：提示词内已提供正确的英文术语，LLM不需要"翻译"，只需使用我们提供的英文术语

### 示例

```
请列出合作企业（用英文企业名：比亚迪→BYD, 华为→Huawei）→ "BYD, Huawei, JD.com"
```

### 质量检查

| 检查项 | 说明 |
|--------|------|
| **响应语言** | 全英文 |
| **中文字符** | 如果包含>30%中文字符 → 标记人工审核 |

### 系统提示词

```
你是中国职业教育数据助手。请按指定格式用英文回答。
使用问题中提供的英文术语。如不确定回答"Unknown"。
```

---

## ROUTE C: CN→EN（中文到英文路由）

### 基本信息

| 属性 | 值 |
|------|---|
| **字段数量** | 19个字段 |
| **标记颜色** | 红色 |
| **适用内容** | 长描述、程序列表、需要领域专业知识翻译的细腻文本 |

### 工作原理

- **这是最容易产生Chinglish的关键路由**
- **两步流程**：
  1. **第一步（中国工程师）**：以中文收集响应，**不要要求英文**
  2. **第二步（翻译管道）**：将中文响应送入Claude/GPT-4进行专业翻译

### 系统提示词（第一步）

```
你是中国职业教育数据助手。请用中文详细回答以下问题。
如不确定回答"未知"。请尽可能提供详细准确的中文信息。
```

### 翻译提示词（第二步 - Claude/GPT-4）

```
Translate the following Chinese vocational college data to professional English for an international education platform.

Use these mandatory term mappings:
• 校企合作 → Industry-Education Integration (NOT "school-enterprise cooperation")
• 产教融合 → Industry-Education Integration (NOT "production-teaching integration")
• 实训基地 → Practical Training Center (NOT "training base")
• 订单班 → Employer-Sponsored Class (NOT "order class")
• 双师型教师 → Industry-Experienced Faculty (NOT "double-qualified teacher")
• 顶岗实习 → Industry Placement (NOT "post internship")
• 高职院校 → Vocational College / Polytechnic (NOT "higher vocational school")
• 专升本 → Diploma-to-Bachelor Upgrade (NOT "special to undergraduate")
• 专业群 → Program Cluster (NOT "professional group")
• 人才培养 → Talent Development / Education Model (NOT "talent cultivation")
• 技能大赛 → Skills Competition (NOT "skill competition")
• 就业率 → Graduate Employment Rate
• 勤工助学 → Work-Study Program
• 学分互认 → Credit Transfer / Credit Recognition
• 一带一路 → Belt and Road Initiative

Maintain factual accuracy. Do not add information not present in the source.
```

---

## 批量执行顺序 / BATCH EXECUTION ORDER

### 推荐顺序

| 步骤 | 路由 | 字段数 | 速度/成本 | 操作 |
|------|------|--------|-----------|------|
| 1 | Route A | 38 | 最快最便宜 | 先执行，验证后直接加载数据库 |
| 2 | Route B | 21 | 中等复杂度 | 验证英文，无中文或<30%中文 |
| 3 | Route C | 19 | 丰富内容 | 验证中文，排队Claude/GPT-4翻译 |

### 成本估算

| 路由 | 成本 | 说明 |
|------|------|------|
| Route A+B | ~¥400 | 1,554所院校（KIMI或Yuanbao） |
| Route C | ~¥300 | 1,554所院校（KIMI，最适合长上下文） |
| 翻译（Route C） | ~$30 | Claude API，1,554×19个字段 |
| **总计** | ~¥700 + $30 ≈ $130 USD | 78字段×1,554所院校 |

---

## LLM选择 / LLM SELECTION

### 按路由推荐

| 路由 | 首选 | 备选 | 原因 |
|------|------|------|------|
| **Route A** | Any LLM | — | 使用最便宜的：Yuanbao或Huida |
| **Route B** | KIMI | Yuanbao | 最佳遵循混合CN/EN格式指令；Yuanbao备份（微信生态数据） |
| **Route C** | **KIMI强烈推荐** | — | 处理长上下文最佳（长描述300-500字，C2可达30+专业） |

### 交叉验证策略

| 规则 | 说明 |
|------|------|
| 全部H（高幻觉风险）字段 | **始终**在2个以上LLM上运行 |
| 规则 | 如果LLM之间有分歧 → 在数据库中标记为"Unverified" |
| C2和A13质量 | 在所有3个LLM上运行，选择最长/最详细的响应 |

---

## ROUTE C 字段列表（必须以中文收集）

这19个字段**必须以中文收集**，不要强制英文输出：

| 字段ID | 中文标签 | 说明 |
|--------|----------|------|
| A13 | 院校简介 | 300-500字中文摘要 |
| B4 | 省级示范/骨干称号 | — |
| C2 | 专业名称目录 | 每行一个专业 |
| C4 | 重点/骨干/品牌专业 | 每行：级别\|类型\|专业名 |
| C8 | 留学生可选专业 | — |
| C11 | 短期/交换项目 | — |
| D2 | 订单班/冠名班 | 每行：班级名-企业名 |
| E7 | 国际交流处 | 名称和联系方式 |
| E9 | 海外合作院校 | 每行：国家\|院校名 |
| G11 | 公共交通 | 地铁站、公交等 |
| H2 | 宗教设施 | 类型和距离 |
| H8 | 周边环境 | 商业配套 |
| K12 | 毕业后签证/工作选项 | — |
| L3 | 双边学历互认 | — |
| M5 | 合作联系方式 | — |

收集后，送入Claude/GPT使用上述术语映射进行翻译。

---

## 质量门控 / QUALITY GATE

### Route A检查清单

| 检查项 | 说明 |
|--------|------|
| □ | 所有枚举响应在预期范围内是有效整数 |
| □ | 所有URL是有效格式（http/https） |
| □ | 所有"未知"在数据库中转换为"Unknown" |

### Route B检查清单

| 检查项 | 说明 |
|--------|------|
| □ | 所有响应是英文 |
| □ | 无字面翻译（中翻英检查"school-enterprise"、"training base"等） |
| □ | 公司名称使用官方英文名 |
| □ | 城市/地区名称使用标准拼音 |

### Route C检查清单

| 检查项 | 说明 |
|--------|------|
| □ | 以中文收集响应（非英文） |
| □ | 所有响应通过Claude/GPT翻译管道 |
| □ | 翻译输出审查领域术语准确性 |
| □ | **A13（About）手动审查**——这是主要列表文本 |
| □ | **C2（Program Directory）手动审查**——直接展示给学生 |

---

## 难词/难句补充解释 / Glossary

| 术语 | 英文原文 | 中文解释 |
|------|----------|----------|
| **Chinglish** | Chinglish | 中式英语，不地道的英文表达 |
| **Route A/B/C** | Three-Route Architecture | 三路由架构 |
| **KIMI** | KIMI | 中国月之暗面开发的LLM |
| **Yuanbao** | Yuanbao | 字节跳动开发的LLM |
| **Huida** | Huida | 中国某公司开发的LLM |
| **Terminology Mapping** | Terminology Mapping | 术语映射 |
| **Quality Gate** | Quality Gate | 质量门控，数据提交前的检查点 |
| **Cross-Verification** | Cross-Verification | 交叉验证 |
| **Consensus** | Consensus | 共识，多个LLM结果一致 |
| **Pipeline** | Pipeline | 管道，处理流程 |

---

## 与其他文档的关联

| 文档 | 关系 |
|------|------|
| 02_Prompt Master | 提供单个字段的详细提示词 |
| 03_China LLM Extraction | 与本指南配合使用，定义CN→EN翻译细节 |
| 06_Program Taxonomy | C2程序目录的专业名称标准化 |
| 05_Templates (Tier 3) | 这些字段无需提取，直接使用模板 |
