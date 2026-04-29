# 07_Enum Mappings 枚举映射表

## 文件意图 / Purpose

本规范定义了 **整数→英文/中文的枚举值映射表**。
- 用途：LLM返回整数（如"1"），后端使用本表映射为英文值后存储
- 流程：LLM returns integer (e.g., "1") → Backend maps to English using this table → Frontend displays English value
- 存储：数据库存储英文值（不是整数）

---

## 落库表（2026-04-24 新增）

本文档的 22 字段 × 129 值映射是 **`sys_dict_type` + `sys_dict_data` 双表**的 Seeder 数据源（按 ruoyi 二级树通用底座设计，详见 [`docs/架构借鉴/字典参数/02_数据模型设计.md`](../../架构借鉴/字典参数/02_数据模型设计.md)）。

**dict_type 命名规则**（按字典语义复用性分前缀）：

| 字段类别 | dict_type 前缀 | 示例 |
|---|---|---|
| College 业务专属 | `college_*` | `college_governance_type` / `college_enrollment_status` / `college_chinese_proficiency_req` / `college_halal_food` |
| 跨业务通用 | `sys_*` | `sys_city_tier` / `sys_cost_level` / `sys_enable_status` / `sys_boolean_flag` |

完整映射规则与每字段对应的 dict_type 命名见 [`02_数据模型设计.md §2.3`](../../架构借鉴/字典参数/02_数据模型设计.md)。

**Seeder 写入策略**：
- `sys_dict_type` 行：每个 field（如 `college_governance_type`）一行，`dict_name` 取该字段的中文显示名（如"院校治理类型"）
- `sys_dict_data` 行：本文档每条枚举映射一行，`dict_value` 取整数串（如 '1'），`dict_label` 取中文（本项目当前不做前端语言切换），英文 label 写入 `remark` 字段作为管理员后台辅助显示
- `tenant_id` 全部填 1（默认租户，按 [ADR08 反转后 L1 多租户底座](../../架构借鉴/RBAC通用底座/08_多租户_Tenant.md)）

---

## 核心概念 / Core Concepts

### 数据流

| 步骤 | 说明 |
|------|------|
| **1. LLM提取** | LLM返回整数（如"1"） |
| **2. 后端映射** | 后端使用本表将整数映射为英文值 |
| **3. 数据库存储** | 存储英文值（如"Public"） |
| **4. 前端显示** | 前端显示英文值 |

### 为什么存储英文而不是整数？

| 原因 | 说明 |
|------|------|
| 可读性 | 数据库直接查询时可读，不需要join查表 |
| 跨语言 | 可以同时支持英文界面和中文界面 |
| 调试方便 | 排查问题时直接看到值，不需要转换 |

---

## 逐字段映射 / Field-by-Field Mappings

---

### A5 Institution Level 办学层次

| 整数值 | 英文（数据库存储） | 中文（提示词选项） | 显示备注 |
|--------|-------------------|-------------------|----------|
| 1 | Higher Vocational College (3-year diploma) | 高职专科 | Most common — 95%+ of colleges |
| 2 | Vocational Undergraduate (4-year bachelor) | 职业本科 | New category since 2019 |
| 3 | Technician College (Skills-focused) | 技师学院 | Rare in this dataset |
| 4 | Unknown | 不确定 | |

---

### A6 Public / Private 办学性质

| 整数值 | 英文（数据库存储） | 中文 | 显示备注 |
|--------|-------------------|------|----------|
| 1 | Public | 公办 | Government-funded |
| 2 | Private | 民办 | Privately-funded |
| 3 | Sino-Foreign Joint Venture | 中外合作办学 | Joint with foreign institution |
| 4 | Unknown | 不确定 | |

---

### A9 Subject Specialization 院校类别

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Science & Technology | 理工 |
| 2 | Comprehensive | 综合 |
| 3 | Business & Finance | 财经 |
| 4 | Agriculture & Forestry | 农林 |
| 5 | Medical & Health | 医药 |
| 6 | Education & Teacher Training | 师范 |
| 7 | Arts & Design | 艺术 |
| 8 | Law & Politics | 政法 |
| 9 | Ethnic Studies | 民族 |
| 10 | Sports & Physical Education | 体育 |
| 11 | Unknown | 不确定 |

---

### B1 National "Double High" Status 双高计划

| 整数值 | 英文（数据库存储） | 中文 | 显示备注 |
|--------|-------------------|------|----------|
| 1 | Not Selected | 未入选 | |
| 2 | High-Level Institution — Tier A | 高水平学校A档 | ★★★★★ |
| 3 | High-Level Institution — Tier B | 高水平学校B档 | ★★★★★ |
| 4 | High-Level Institution — Tier C | 高水平学校C档 | ★★★★★ |
| 5 | High-Level Program Cluster — Tier A | 高水平专业群A档 | ★★★★ |
| 6 | High-Level Program Cluster — Tier B | 高水平专业群B档 | ★★★★ |
| 7 | High-Level Program Cluster — Tier C | 高水平专业群C档 | ★★★★ |
| 8 | Unknown | 不确定 | |

---

### C5 Program Duration 标准学制

| 整数值 | 英文（数据库存储） | 中文 | 显示备注 |
|--------|-------------------|------|----------|
| 1 | 3-Year Program | 三年制 | Standard vocational diploma |
| 2 | 2-Year Program | 二年制 | Accelerated |
| 3 | 5-Year Integrated (post-middle-school) | 五年一贯制 | Entry after junior high |
| 4 | 3+2 Diploma-to-Bachelor Articulation | 专本贯通 | Direct bachelor pathway |
| 5 | Unknown | 不确定 | |

---

### C6 Study & Internship Model 培养模式

| 整数值 | 英文（数据库存储） | 中文 | 显示备注 |
|--------|-------------------|------|----------|
| 1 | "2+1" Model — 2 years campus + 1 year industry placement | 2+1模式 | Most common |
| 2 | "2.5+0.5" Model — 2.5 years campus + 0.5 year placement | 2.5+0.5模式 | |
| 3 | "2+0.5+0.5" Model — 2 years campus + training + placement | 2+0.5+0.5模式 | |
| 4 | Full Campus-Based (no structured placement) | 全程校内3+0 | Rare |
| 5 | Mixed — varies by program | 因专业而异 | |
| 6 | Unknown | 不确定 | |

---

### C12 Qualification Awarded 授予学历/证书

| 整数值 | 英文（数据库存储） | 中文 | 显示备注 |
|--------|-------------------|------|----------|
| 1 | Diploma — Higher Vocational (3-year) | 大专文凭 | Most common |
| 2 | Vocational Bachelor's Degree (4-year) | 职业本科学位 | |
| 3 | Both available (some programs offer bachelor) | 两者都有 | |
| 4 | Certificate only — non-degree | 培训证书 | Short-term programs only |
| 5 | Unknown | 不确定 | |

---

### D9 Key Internship Industries 主要实习行业

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Automotive & New Energy Vehicles | 汽车/新能源车 |
| 2 | Aviation | 航空 |
| 3 | IT / Software | IT/软件 |
| 4 | E-Commerce | 电子商务 |
| 5 | Healthcare | 医疗健康 |
| 6 | Hospitality & Food Service | 酒店餐饮 |
| 7 | Construction & Engineering | 建筑工程 |
| 8 | Agriculture | 农业 |
| 9 | Logistics | 物流 |
| 10 | Finance | 金融 |
| 11 | Renewable Energy | 新能源 |
| 12 | Robotics / AI | 机器人/AI |
| 13 | Education | 教育 |
| 14 | Culture & Arts | 文化艺术 |
| 15 | Manufacturing | 制造业 |

---

### D10 Intl Student Internship Access 留学生实习机会

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Yes — equal access with domestic students | 与国内学生同等 |
| 2 | Yes — with restrictions (industry/visa limits) | 有限制 |
| 3 | No — domestic students only | 仅国内学生 |
| 4 | Depends on program | 视专业而定 |
| 5 | Unknown | 不确定 |

---

### E1 Intl Student Enrollment Status 是否招留学生

| 整数值 | 英文（数据库存储） | 中文 | 显示备注 |
|--------|-------------------|------|----------|
| 1 | Actively Enrolling | 正在招收 | **GREEN flag** |
| 2 | Licensed — Not Currently Enrolling | 有资格但未招收 | YELLOW flag |
| 3 | Not Licensed | 无资格 | 卡片应隐藏 |
| 4 | Unknown | 不确定 | |

---

### E4 Visa Support 签证类型

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | X1 Visa — long-term study (>180 days) | X1签证 |
| 2 | X2 Visa — short-term study (≤180 days) | X2签证 |
| 3 | Both X1 and X2 | 两种都支持 |
| 4 | Unknown | 不确定 |

---

### E8 English Language Support 英语服务能力

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Full English services | 全英文服务 |
| 2 | Partial English services | 部分英文 |
| 3 | Chinese only | 仅中文 |
| 4 | Unknown | 不确定 |

---

### E10 Chinese Proficiency Requirement 汉语水平要求

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | HSK 4 or above | HSK4+ |
| 2 | HSK 3 | HSK3 |
| 3 | HSK 1-2 | HSK1-2 |
| 4 | No requirement — training provided | 无要求 |
| 5 | Depends on program | 视专业而定 |
| 6 | Unknown | 不确定 |

---

### E12 Student Services 生活服务

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Airport pickup | 接机 |
| 2 | Bank account assistance | 银行开户 |
| 3 | SIM card assistance | SIM卡 |
| 4 | Cultural activities | 文化活动 |
| 5 | Buddy / mentor program | 学伴制度 |
| 6 | Career counseling | 职业辅导 |

**备注**：此字段为多选，可能返回如"1,3,4"表示提供接机、SIM卡和文化活动。

---

### F1 Intake Semesters 招生批次

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Fall only — September | 仅秋季 |
| 2 | Spring + Fall | 春季+秋季 |
| 3 | Rolling admissions | 滚动招生 |
| 4 | Contact to confirm | 需联系确认 |
| 5 | Unknown | 不确定 |

---

### F4 Required Documents 申请材料

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Passport copy | 护照 |
| 2 | Academic transcripts | 成绩单 |
| 3 | Diploma/degree certificate | 毕业证 |
| 4 | Passport-sized photos | 证件照 |
| 5 | Health examination form | 体检表 |
| 6 | Non-criminal record certificate | 无犯罪证明 |
| 7 | Bank statement / financial proof | 银行流水 |
| 8 | HSK certificate | HSK证书 |
| 9 | Application form | 申请表 |
| 10 | Study plan / personal statement | 学习计划 |

**备注**：此字段为多选，可能返回如"1,2,3,5,6"。

---

### F8 How to Apply 报名方式

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Online via college website | 官网在线申请 |
| 3 | Email application | 邮件申请 |
| 4 | Through authorized agent only | 仅通过代理 |
| 5 | Unknown | 不确定 |

---

### H1 Halal Food Availability 清真餐饮

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Dedicated halal canteen/counter on campus | 校内清真食堂 |
| 2 | Halal options in main canteen | 主食堂有清真选项 |
| 3 | Halal restaurants nearby (off-campus) | 仅校外有 |
| 4 | None available | 无 |
| 5 | Unknown | 不确定 |

**备注**：H1=1或H1=2时在01卡片显示🕌 Halal，H1=3,4,5或NULL时完全隐藏。

---

### H3 Campus Security 校园管理模式

| 整数值 | 英文（数据库存储） | 中文 | 显示备注 |
|--------|-------------------|------|----------|
| 1 | Gated campus — ID card access | 封闭式管理 | Most Chinese campuses |
| 2 | Semi-open campus | 半开放 | |
| 3 | Open campus | 开放式 | Rare |
| 4 | Unknown | 不确定 | |

---

### H5 Campus Wi-Fi & IT 数字基础设施

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | Campus-wide Wi-Fi | 全校WiFi |
| 3 | Computer labs | 电脑机房 |
| 4 | Smart campus card system | 智慧校园一卡通 |

**备注**：此字段为多选。

---

### J8 Payment Methods 缴费方式

| 整数值 | 英文（数据库存储） | 中文 |
|--------|-------------------|------|
| 1 | International bank wire transfer | 国际银行电汇 |
| 2 | Third-party platform (e.g., Flywire) | 第三方支付平台 |
| 3 | Cash / card on arrival | 到校后现金/刷卡 |
| 4 | WeChat Pay / Alipay | 微信/支付宝 |
| 5 | Through authorized agent | 通过代理机构代缴 |
| 6 | Unknown | 不确定 |

---

### J6 Regional Cost Level 区域费用水平

| 整数值 | 英文（数据库存储） | 显示备注 |
|--------|-------------------|----------|
| 1 | Very Affordable — well below average for this region | 绿色徽章 |
| 2 | Affordable — below average for this region | 绿色徽章 |
| 3 | Average — typical cost for this city/province | 灰色徽章 |
| 4 | Above Average — pricier than most nearby colleges | 琥珀色徽章 |
| 5 | Premium — well above average for this region | 琥珀色徽章 |

**备注**：J6值决定01卡片Slot 5b的徽章颜色。

---

## Unknown Handling 未知值处理

| 场景 | 建议处理 |
|------|----------|
| LLM返回"未知" | 存储为"Unknown"或NULL |
| LLM返回无效整数（如99） | 记录为数据质量事件，人工审核 |
| LLM返回非数字（如"yes"） | 记录为数据质量事件，拒绝该字段 |

---

## 难词/难句补充解释 / Glossary

| 术语 | 英文原文 | 中文解释 |
|------|----------|----------|
| **Enum Mapping** | Enum Mapping | 枚举映射表 |
| **Integer to English** | Integer to English | 整数到英文的转换 |
| **Double High / 双高** | National Double High Plan | 中国高水平高职学校和专业建设计划 |
| **High-Level Program Cluster** | High-Level Program Cluster | 高水平专业群 |
| **Articulation** | Articulation | 衔接，升学通道 |
| **Gated Campus** | Gated Campus | 封闭式校园（需刷卡进入） |
| **Halal** | Halal | 清真，符合伊斯兰教律法的食品 |
| **Flywire** | Flywire | 第三方留学缴费平台 |

---

## 与其他文档的关联

| 文档 | 关系 |
|------|------|
| 02_Prompt Master | 所有LLM提取的枚举字段都依赖本表进行映射 |
| 01_Card View Spec | E1、H1、J6等枚举值直接影响卡片显示 |
| 04_Fees Extraction | J8（缴费方式）使用本表映射 |
