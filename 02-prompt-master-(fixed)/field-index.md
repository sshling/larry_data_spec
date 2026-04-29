# field-index 全字段索引 / Master Field Index

> **109 个字段统一索引**：02 系列 101 个（源自 `02_Prompt Master (FIXED).xlsx`）+ 04 系列 8 个 J-Fees（源自 `04_Fees Extraction.xlsx`）。本文为全部字段的中英文名索引——通过字段 ID 即可定位双语名称。04 系列字段的验证规则、幻觉风险、计算公式详见 [`../04-fees-extraction/field-index.md`](../04-fees-extraction/field-index.md)。
>
> Excel 行号：02 系列填具体行；04 系列字段统一标 `04` 表示来自 04 xlsx。

---

## A-Identity 身份信息

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 1 | 3 | A1 | College Name (English) | 英文校名 | 1 | LLM |
| 2 | 4 | A2 | College Name (Chinese) | 中文校名 | 1 | DATABASE |
| 3 | 5 | A4 | National Institution Code | 院校代码 | 1 | DATABASE |
| 4 | 6 | A5 | Institution Level | 办学层次 | 1 | LLM |
| 5 | 7 | A6 | Public / Private | 办学性质 | 1 | LLM |
| 6 | 8 | A8 | Year Established | 创办时间 | 2 | LLM |
| 7 | 9 | A9 | Subject Specialization | 院校类别 | 2 | LLM |
| 8 | 10 | A10 | Logo | 校徽URL | 2 | SCRAPE |
| 9 | 11 | A11 | Official Website | 官方网站 | 1 | LLM |
| 10 | 12 | A12 | International Office Website | 国际处网站 | 2 | LLM |
| 11 | 13 | A13 | About | 院校简介 | 1 | LLM |

## B-Quality 质量评级

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 12 | 15 | B0 | Quality Rating | 综合质量等级 | 1 | COMPUTED |
| 13 | 16 | B1 | National "Double High" Status | 双高计划 | 1 | LLM |
| 14 | 17 | B4 | Provincial Recognition | 省级示范/骨干 | 2 | LLM |
| 15 | 18 | B5 | Bachelor's Upgrade Rate | 专升本率 | 1 | LLM |

## C-Programs 专业信息

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 16 | 20 | C1 | Total Programs Offered | 招生专业数 | 1 | LLM |
| 17 | 21 | C2 | Program Directory | 专业目录 | NULL | LLM |
| 18 | 22 | C4 | Featured Programs | 重点/骨干/品牌专业 | 1 | LLM |
| 19 | 23 | C5 | Program Duration | 标准学制 | 1 | LLM |
| 20 | 24 | C6 | Study & Internship Model | 培养模式 | 1 | LLM |
| 21 | 25 | C7 | Internship Arrangement | 实习安排 | 1 | LLM |
| 22 | 26 | C8 | Programs for International Students | 留学生可选专业 | 1 | LLM |
| 23 | 27 | C9 | English-Taught Programs | 英语/双语授课专业 | 1 | LLM |
| 24 | 28 | C10 | Chinese Language Preparation | 汉语预科/培训 | 1 | LLM |
| 25 | 29 | C11 | Short-Term & Exchange Programs | 短期/交换项目 | 2 | LLM |
| 26 | 30 | C12 | Qualification Awarded | 授予学历/证书 | 1 | LLM |
| 27 | 32 | C14 | Professional Certifications | 可获职业资格证书 | 2 | LLM |
| 28 | 121 | C15 | Post-Diploma Pathway (Zhuanben) | 专升本说明 | 3 | TEMPLATE |

## D-Industry 行业合作

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 29 | 34 | D1 | Corporate Partners | 合作企业 | 1 | LLM |
| 30 | 35 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | NULL | LLM |
| 31 | 36 | D7 | Luban Workshop (Overseas) | 鲁班工坊 | 2 | LLM |
| 32 | 37 | D8 | International TVET Cooperation Programs | 国际职教合作项目 | 1 | LLM |
| 33 | 38 | D9 | Key Internship Industries | 主要实习行业 | 1 | LLM |
| 34 | 39 | D10 | Internship Access for International Students | 留学生实习机会 | NULL | LLM |

## E-IntlSvc 留学生服务

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 35 | 41 | E1 | International Student Enrollment Status | 是否招留学生 | 1 | LLM |
| 36 | 42 | E2 | International Student Count | 留学生人数 | NULL | LLM |
| 37 | 43 | E3 | Student Nationalities | 留学生来源国 | 2 | LLM |
| 38 | 44 | E4 | Visa Support | 签证类型 | 1 | TEMPLATE |
| 39 | 45 | E5 | Scholarships & Financial Aid | 留学生奖学金 | 1 | MANUAL |
| 40 | 46 | E6 | Student Accommodation | 留学生宿舍 | 1 | LLM |
| 41 | 47 | E7 | International Student Office | 国际交流处 | 2 | LLM |
| 42 | 48 | E8 | English Language Support | 英语服务能力 | 1 | LLM |
| 43 | 49 | E9 | Partner Universities Abroad | 海外合作院校 | 1 | LLM |
| 44 | 50 | E10 | Chinese Proficiency Requirement | 汉语水平要求 | 1 | LLM |
| 45 | 51 | E12 | Student Services | 生活服务 | 2 | LLM |
| 46 | 52 | E13 | Part-Time Work Policy | 留学生勤工助学政策 | 1 | LLM |

## F-Admissions 招生入学

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 47 | 56 | F1 | Intake Semesters | 招生批次 | 1 | LLM |
| 48 | 57 | F2 | Application Deadline | 报名截止日期 | NULL | LLM |
| 49 | 58 | F3 | Academic Calendar | 学年校历 | 2 | TEMPLATE |
| 50 | 59 | F4 | Required Documents | 申请材料 | 1 | TEMPLATE |
| 51 | 60 | F5 | Health Check Requirement | 体检要求 | 2 | TEMPLATE |
| 52 | 61 | F6 | Age Requirement | 年龄要求 | 2 | TEMPLATE |
| 53 | 62 | F7 | Admission Processing Time | 审批周期 | 2 | LLM |
| 54 | 63 | F8 | How to Apply | 报名方式 | NULL | LLM |

## G-Location 地理位置

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 55 | 65 | G1 | Province | 省/直辖市 | 1 | DATABASE |
| 56 | 66 | G2 | City | 城市 | 1 | LLM |
| 57 | 67 | G3 | District | 区/县 | 2 | LLM |
| 58 | 68 | G4 | Campus Address | 校区地址 | 1 | LLM |
| 59 | 69 | G5 | Map Coordinates | 地理坐标 | 2 | COMPUTED |
| 60 | 70 | G8 | City Classification | 城市等级 | 1 | COMPUTED |
| 61 | 71 | G9 | Nearest International Airport | 最近国际机场 | 2 | LLM |
| 62 | 72 | G10 | Nearest High-Speed Rail Station | 最近高铁站 | 3 | LLM |
| 63 | 73 | G11 | Local Transportation | 公共交通 | 2 | LLM |
| 64 | 74 | G12 | Climate & Weather | 气候类型 | 2 | COMPUTED |
| 65 | 75 | G13 | Estimated Monthly Living Cost | 月生活费(元) | 1 | COMPUTED |
| 66 | 76 | G14 | Campus Photos | 校园照片 | NULL | SCRAPE |

## H-Livability 生活便利性

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 67 | 78 | H1 | Halal Food Availability | 清真餐饮 | 1 | LLM |
| 68 | 79 | H2 | Religious Facilities Nearby | 附近宗教设施 | NULL | LLM |
| 69 | 80 | H3 | Campus Security | 校园管理模式 | 2 | LLM |
| 70 | 81 | H4 | Medical & Health Services | 医疗设施 | 2 | LLM |
| 71 | 82 | H5 | Campus Wi-Fi & IT | 数字基础设施 | 2 | LLM |
| 72 | 83 | H6 | On-Campus Dining | 餐饮 | 3 | LLM |
| 73 | 84 | H8 | Surrounding Area | 校园周边 | NULL | LLM |

## I-Enrollment 招生规模

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 74 | 86 | I1 | Total Student Enrollment | 在校生总数 | 1 | LLM |
| 75 | 87 | I2 | Faculty Count | 教职工总数 | NULL | LLM |
| 76 | 88 | I3 | Full-Time Teaching Staff | 专任教师数 | 2 | LLM |
| 77 | 89 | I4 | Student-to-Teacher Ratio | 生师比 | 2 | COMPUTED |
| 78 | 90 | I5 | Industry-Experienced Faculty % | 双师型教师比例 | 2 | LLM |
| 79 | 91 | I6 | Senior Faculty | 高级职称教师 | 3 | LLM |
| 80 | 92 | I7 | Visiting Industry Lecturers | 企业兼职教师 | 3 | LLM |
| 81 | 93 | I8 | Institution Size | 办学规模 | NULL | COMPUTED |

## K-Outcomes 就业结果

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 82 | 95 | K1 | Graduate Employment Rate | 就业率 | 1 | LLM |
| 83 | 96 | K2 | Average Starting Salary | 平均起薪 | NULL | LLM |
| 84 | 97 | K12 | Post-Graduation Work & Visa Options | 毕业后签证/工作选项 | 1 | TEMPLATE |
| 85 | 99 | K10 | Data Reference Year | 数据年份 | 1 | MANUAL |
| 86 | 100 | K11 | Data Disclaimer | 数据说明 | NULL | COMPUTED |

## L-Credential 学历认证

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 87 | 103 | L2 | Credential Verified (CHESICC) | 学信网可查 | 3 | TEMPLATE |
| 88 | 104 | L3 | Bilateral Degree Recognition | 双边学历互认 | 2 | TEMPLATE |
| 89 | 107 | L6 | International Quality Marks | 国际质量认证 | NULL | LLM |

## J-Fees 费用

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---|---|---|---|---|---|
| 90 | 04R003 | J2a | Degree Program Tuition | 学历教育学费 | 1 | LLM | [`04-fees-extraction/field-090-j2a-degree-program-tuition.md`](../04-fees-extraction/field-090-j2a-degree-program-tuition.md) |
| 91 | 04R009 | J2b | Language Program Tuition | 汉语培训学费 | 1 | LLM | [`04-fees-extraction/field-091-j2b-language-program-tuition.md`](../04-fees-extraction/field-091-j2b-language-program-tuition.md) |
| 92 | 04R004 | J3 | Accommodation Fee | 住宿费 | 1 | LLM | [`04-fees-extraction/field-092-j3-accommodation-fee.md`](../04-fees-extraction/field-092-j3-accommodation-fee.md) |
| 93 | 122 | J6 | Regional Cost Level | 区域费用水平 | 1 | LLM | [`field-093-j6.md`](./field-093-j6.md) |
| 94 | 04R014 | J7a | Year 1 Total — Degree Program | 首年总费用（学历） | 1 | COMPUTED | [`04-fees-extraction/field-094-j7a-year1-total-degree.md`](../04-fees-extraction/field-094-j7a-year1-total-degree.md) |
| 95 | 04R015 | J7b | Year 1 Total — Language Prep | 首年总费用（语言预科） | 1 | COMPUTED | [`04-fees-extraction/field-095-j7b-year1-total-language.md`](../04-fees-extraction/field-095-j7b-year1-total-language.md) |
| 96 | 04R006 | J8 | Payment Methods | 缴费方式 | 1 | LLM | [`04-fees-extraction/field-096-j8-payment-methods.md`](../04-fees-extraction/field-096-j8-payment-methods.md) |
| 97 | 04R005 | J9 | Average Meal Cost | 平均餐费 | 2 | LLM | [`04-fees-extraction/field-097-j9-average-meal-cost.md`](../04-fees-extraction/field-097-j9-average-meal-cost.md) |
| 98 | 04R013 | J9m | Estimated Monthly Meal Cost | 预估月餐费 | 2 | COMPUTED | [`04-fees-extraction/field-098-j9m-monthly-meal-cost.md`](../04-fees-extraction/field-098-j9m-monthly-meal-cost.md) |

## M-Contact 联系方式

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 99 | 109 | M1 | Contact Email | 联系邮箱 | 1 | LLM |
| 100 | 110 | M2 | Phone | 联系电话 | NULL | LLM |
| 101 | 111 | M3 | WeChat Official Account | 微信公众号 | 2 | LLM |
| 102 | 112 | M4 | Social Media Accounts | 社交媒体 | 3 | SCRAPE |
| 103 | 113 | M5 | Partnership Inquiry Contact | 合作联系 | 2 | LLM |
| 104 | 114 | M6 | Enquire via Alifa | 通过Alifa咨询 | NULL | COMPUTED |

## N-Metadata 元数据

| seq | row num | 字段ID | 英文名 | 中文名 | Tier | Source |
|---|---------|--------|--------|-------|------|--------|
| 105 | 116 | N1 | Last Updated | 最后验证日期 | 1 | COMPUTED |
| 106 | 117 | N2 | Data Sources | 数据来源 | NULL | COMPUTED |
| 107 | 118 | N3 | Verification Status | 验证状态 | 1 | COMPUTED |
| 108 | 119 | N4 | Profile Completeness | 完整度 | 2 | COMPUTED |
| 109 | 120 | N5 | Claimed by Institution | 院校已认领 | 3 | COMPUTED |

---

## 统计 / Statistics

| 类型 / Type | 数量 / Count |
|---|---|
| 02 系列字段数 / 02-series fields | 101 |
| 04 系列字段数 / 04-series fields (J-Fees) | 8 |
| **02+04 总字段数 / Total (02+04)** | **109** |
| LLM 字段（02+04）/ LLM fields (02+04) | 75 |
| Tier=NULL 总计 / Tier=NULL total | **17**（12 LLM + 4 COMPUTED + 1 SCRAPE） |

---

## Tier 缺失的字段（需补充）/ Fields with NULL Tier (Need Backfill)

| seq | row num | 字段ID | 英文名 | 中文名 | Source |
|---|---|---|---|---|---|
| 17 | 21 | C2 | Program Directory | 专业目录 | LLM |
| 30 | 35 | D2 | Employer-Sponsored Classes | 订单班/冠名班 | LLM |
| 34 | 39 | D10 | Internship Access for International Students | 留学生实习机会 | LLM |
| 36 | 42 | E2 | International Student Count | 留学生人数 | LLM |
| 48 | 57 | F2 | Application Deadline | 报名截止日期 | LLM |
| 54 | 63 | F8 | How to Apply | 报名方式 | LLM |
| 66 | 76 | G14 | Campus Photos | 校园照片 | SCRAPE |
| 68 | 79 | H2 | Religious Facilities Nearby | 附近宗教设施 | LLM |
| 73 | 84 | H8 | Surrounding Area | 校园周边 | LLM |
| 75 | 87 | I2 | Faculty Count | 教职工总数 | LLM |
| 81 | 93 | I8 | Institution Size | 办学规模 | COMPUTED |
| 83 | 96 | K2 | Average Starting Salary | 平均起薪 | LLM |
| 86 | 100 | K11 | Data Disclaimer | 数据说明 | COMPUTED |
| 89 | 107 | L6 | International Quality Marks | 国际质量认证 | LLM |
| 100 | 110 | M2 | Phone | 联系电话 | LLM |
| 104 | 114 | M6 | Enquire via Alifa | 通过Alifa咨询 | COMPUTED |
| 106 | 117 | N2 | Data Sources | 数据来源 | COMPUTED |
