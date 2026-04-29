# 03 China LLM Extraction 中国 LLM 数据提取规范

## 文件意图 / Purpose

本规范定义 **Alifa Education 职业学院数据的 LLM 提取流程**——相比 [`02-prompt-master-(fixed).md`](./02-prompt-master-(fixed).md) 的核心增量是**新增两列**：

**Route 列**（明确数据提取路径 A/B/C）

 **CN→EN Translation Prompt 列**（约束中译英标准化）。架构为 **2-tier 简化版**（取消了 Claude/GPT tier）。

逐字段的提示词、Route、Tier、Batch、CN→EN 翻译片段→ [`03-1-fields-detail.md`](./03-1-fields-detail.md)。

---

## 核心概念 / Core Concepts

### Route（路由）—— 数据提取路径

| 路由 | 含义 | 处理流程 |
|------|------|----------|
| **A: DIRECT** | 直接响应 | LLM 直接返回英文值或枚举编号（1-4 等），无需翻译 |
| **B: EN-SHORT** | 英文短响应 | LLM 直接返回简短英文（如 URL、学校名等） |
| **C: CN→EN** | 中文 → 英文 | LLM 先返回中文内容，再通过 CN→EN Translation Prompt 翻译为英文 |

### Tier（提取层级）

| Tier | 含义 |
|------|------|
| **1** | 最高优先级，优先提取 |
| **2** | 中优先级，可延后 |

### Hall.（幻觉风险）

| 风险等级 | 含义 |
|----------|------|
| **H** | High Risk，LLM 容易产生幻觉 |
| **M** | Medium Risk，中等风险 |
| **L** | Low Risk，风险较低 |

---

## CN→EN Translation Prompt 通用规则

### CRITICAL RULES（核心规则）

- Write as if a native English speaker authored this from scratch — NOT as a translation from Chinese.
  —— 像母语者原创一样写作，不要逐字翻译
- Do NOT translate literally. Rephrase Chinese concepts into natural English equivalents.
  —— 不要直译，将中文概念改写为自然的英文表达

### 必须避免的中式英语（Chinglish）改写

| 错误表达 ✗ | 正确表达 ✓ |
|------------|------------|
| school-enterprise cooperation | industry-education integration 或 enterprise cooperation |
| training base | practical training center |
| order class | employer-sponsored class |
| double-qualified teacher | industry-experienced faculty |
| post internship / top-post internship | industry placement |
| higher vocational school | vocational college 或 polytechnic |
| upgrade to undergraduate | diploma-to-bachelor upgrade |
| talent cultivation | talent development 或 education model |
| professional group | program cluster |
| production-teaching integration | industry-education integration |
| naming class | branded class |

### 术语映射 / Term Mappings

| 中文术语 | 英文表达 |
|----------|----------|
| 大专 | diploma 或 associate-level qualification |
| 职业本科 | vocational bachelor's degree |
| 学信网 | CHESICC |
| 一带一路 | Belt and Road Initiative |
| 国家示范 | National Demonstration |
| 国家骨干 | National Backbone |
| 双高计划 | National Double High Plan |
| 重点专业 | key program |
| 骨干专业 | backbone program |
| 品牌专业 | signature program |
| 特色专业 | featured program |

### 公司名称标准化

| 中文名 | 官方英文 |
|--------|----------|
| 比亚迪 | BYD |
| 华为 | Huawei |
| 长安汽车 | Changan Auto |
| 京东 | JD.com |
| 顺丰 | SF Express |
| 吉利 | Geely |
| 中兴 | ZTE |
| 大疆 | DJI |
| 美的 | Midea |
| 格力 | Gree |

### Program Name Standardization（专业名称标准化 · Top 30）

使用 Alifa Program Taxonomy（187 标准化专业名）。完整专业分类法见 [`06-program-taxonomy.md`](./06-program-taxonomy.md)。

| 中文专业 | 标准化英文 |
|----------|------------|
| 计算机应用技术 | Applied Computing |
| 护理 | Nursing |
| 电子商务 | E-Commerce |
| 大数据与会计 | Data-Driven Accounting |
| 机电一体化技术 | Mechatronics Technology |
| 建筑工程技术 | Construction Engineering Technology |
| 工商企业管理 | Business Administration |
| 软件技术 | Software Engineering Technology |
| 大数据技术 | Big Data Technology |
| 新能源汽车技术 | New Energy Vehicle Technology |
| 学前教育 | Early Childhood Education |
| 旅游管理 | Tourism Management |
| 酒店管理与数字化运营 | Hospitality Management & Digital Operations |
| 市场营销 | Marketing |
| 空中乘务 | Aviation Service & Cabin Crew |
| 人工智能技术应用 | Applied Artificial Intelligence |
| 物联网应用技术 | Internet of Things (IoT) Technology |
| 工业机器人技术 | Industrial Robotics Technology |
| 电气自动化技术 | Electrical Automation Technology |
| 现代物流管理 | Modern Logistics Management |
| 汽车检测与维修技术 | Automotive Inspection & Maintenance |
| 数字媒体艺术设计 | Digital Media Art & Design |
| 工程造价 | Construction Cost Engineering |
| 城市轨道交通运营管理 | Urban Rail Transit Operations Management |
| 康复治疗技术 | Rehabilitation Therapy |
| 药学 | Pharmacy |
| 金融服务与管理 | Financial Services & Management |
| 跨境电子商务 | Cross-Border E-Commerce |
| 云计算技术应用 | Cloud Computing Technology |
| 动漫设计 | Animation & Comic Design |

### MOE Category Mapping（教育部专业类别映射）

| 编号 | 英文类别 |
|------|----------|
| 1 | Agriculture, Forestry & Animal Husbandry |
| 2 | Resources, Environment & Safety |
| 3 | Energy, Power & Materials |
| 4 | Civil Engineering & Construction |
| 5 | Water Conservancy & Hydropower |
| 6 | Equipment Manufacturing & Engineering |
| 7 | Biology & Chemical Engineering |
| 8 | Light Industry & Textiles |
| 9 | Food, Pharmaceuticals & Grain |
| 10 | Transportation & Logistics |
| 11 | Electronics & Information Technology |
| 12 | Medical & Health Sciences |
| 13 | Business, Finance & Commerce |
| 14 | Tourism & Hospitality |
| 15 | Culture & Arts |
| 16 | Journalism & Communication |
| 17 | Education & Physical Education |
| 18 | Public Security & Justice |
| 19 | Public Administration & Services |

---

## 字段索引

11 个字段的逐项明细（A1 / A5 / A6 / A8 / A9 / A11 / A12 / A13 / B1 / B4 / B5）→ [`03-1-fields-detail.md`](./03-1-fields-detail.md)。

### Route 类型分布（在已详细化的 11 字段内）

| Route | 字段示例 | 说明 |
|-------|----------|------|
| A: DIRECT | A5, A6, A8, A9, A11, A12, B1, B5 | LLM 直接返回，无需翻译 |
| B: EN-SHORT | A1 | LLM 返回简短英文 |
| C: CN→EN | A13, B4 | LLM 返回中文，再翻译为英文 |

### Batch 分组

| Batch | 包含字段类型 |
|-------|-------------|
| 1 | A-Identity（身份信息） |
| 2 | B-Quality（质量评级） |
| ... | 完整 12 batches 见 [`10-batch-groups.md`](./10-batch-groups.md) |

---

## 难词 / 术语补充 / Glossary

| 术语 | 英文原文 | 中文解释 |
|------|----------|----------|
| **Route** | Route | 路由，数据提取的路径/通道 |
| **DIRECT** | Direct | 直接响应，无需额外处理 |
| **EN-SHORT** | English Short | 英文短响应 |
| **CN→EN** | Chinese to English | 中文翻译为英文的两步流程 |
| **Chinglish** | Chinglish | 中式英语，不地道的英文表达 |
| **Hallucination** | Hallucination | 幻觉，LLM 生成虚假信息 |
| **Batch** | Batch | 批处理，分组调用 LLM |
| **Tier** | Tier | 层级，优先级 |
| **MOE** | Ministry of Education | 教育部 |
| **Double High Plan / 双高计划** | National Double High Plan | 中国高水平高职学校和专业建设计划 |
| **Vocational College** | Vocational College | 职业学院 |
| **Polytechnic** | Polytechnic | 理工学院/职业学院（国际常用词） |
| **Program Taxonomy** | Program Taxonomy | 专业分类体系，标准化专业名称库 |

---

## 与 02 系列的关系

| 对比项 | 02 Prompt Master | 03 China LLM Extraction |
|--------|------------------|-------------------------|
| **CN→EN Prompt 列** | 无 | **有**（新增核心列） |
| **Route 列** | 无 | **有**（明确数据路径） |
| **用途** | 全部 101 字段的 LLM 抽取中文提示词 | 重点字段的"翻译流程增强"案例集 |
| **覆盖** | 101 字段 | 11 字段（A-Identity 8 + B-Quality 3） |
| **关系** | 基础提示词库 | 02 的增强版，补充翻译流程 |
