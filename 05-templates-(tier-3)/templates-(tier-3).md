# 05_Templates (Tier 3) 通用模板规范

## 文件意图 / Purpose

本规范定义了 **Tier 3 通用模板** —— 这些字段对所有1,554所职业学院都是相同或几乎相同的。
- 用途：一次写入，应用于所有院校，**零API调用成本**
- 核心理念：这些"通用事实"不应该由LLM为每个院校单独生成，避免大量幻觉风险
- 成本节省：6个模板 × 1,554所院校 = **9,324次API调用节省**

---

## 核心概念 / Core Concepts

### Tier 3 模板字段

| 特点 | 说明 |
|------|------|
| **通用性** | 对所有1,554所院校几乎相同 |
| **一次性** | 写一次，应用到所有院校 |
| **零成本** | 不需要API调用 |
| **可覆盖** | 如果特定院校有显著差异，可以手动覆盖 |

### Override Logic（覆盖逻辑）

| 步骤 | 说明 |
|------|------|
| 1 | 在Tier 1（China LLM）提取期间，如果LLM返回与模板显著矛盾的响应（如院校说"年龄限制16-25"而不是"18-30"），标记进行人工审核 |
| 2 | 院校特定答案只有在人工验证后才能覆盖模板 |

### Display Logic（显示逻辑）

| 规则 | 说明 |
|------|------|
| **默认显示** | 模板内容作为默认值显示在所有院校列表页 |
| **覆盖显示** | 如果存在针对特定院校的覆盖值，显示覆盖值 |
| **透明显示** | 考虑同时显示两者："Standard: [模板] \| This college: [覆盖]" |

---

## 逐模板详细说明 / Template Detail

---

### J5 Insurance Fee 保险费

| 属性 | 值 |
|------|---|
| **字段ID** | J5 |
| **中文标签** | 保险费 |
| **Section** | J-Fees |
| **优先级** | **Mandatory（强制）** |

**标准答案（英文）**：
```
强制性：约每年 600–800 元人民币。
Mandatory: approximately RMB 600–800 per year.

所有在华国际学生均须按教育部规定购买综合医疗保险。
All international students in China are required to purchase comprehensive medical insurance as mandated by the Ministry of Education.

此为国家政策,并非各院校自行决定。
This is a national policy, not a college-specific decision.

保障范围包括:
Coverage includes:

• 门诊及住院医疗
• Outpatient and inpatient medical treatment

• 意外伤害
• Accidental injury

• 住院津贴
• Hospitalization allowance

• 个人责任险(部分保单含此项)
• Personal liability (some policies)

办理方式:
How it works:

• 多数院校在新生入学时通过指定保险公司(如中国平安、中国人保)统一办理团体保险
• Most colleges arrange group insurance through a designated provider (e.g., Ping An Insurance, PICC) at enrollment

• 学生在缴纳学费及住宿费时一并缴纳保险费
• Students pay the insurance fee together with tuition and accommodation

• 保险有效期为整个学年
• Insurance is valid for the full academic year

• 保障自注册之日起生效
• Coverage begins from the registration date

参考费用:每年 600 元人民币(基础型)至 800 元人民币(综合型)
Typical cost: RMB 600/year (basic) to RMB 800/year (comprehensive)

注意:已持有境外医疗保险(例如来自学生本国的保险)的学生,通常仍须购买中国境内的保险——多数院校不接受境外保险作为替代。
Note: Students with existing international health insurance (e.g., from home country) may still be required to purchase the Chinese policy — most colleges do not accept foreign insurance as a substitute.
```

**覆盖条件**：只有当院校的收费显著超出600-800范围（罕见）或与高级保险公司有特殊安排时才覆盖。

**来源/依据**：教育部规定：《高等学校接收外国留学生管理规定》。所有院校通用。

---

### F3 Academic Calendar 学年校历

| 属性 | 值 |
|------|---|
| **字段ID** | F3 |
| **中文标签** | 学年校历 |
| **Section** | F-Admissions |

**标准答案（英文）**：
```
Fall Semester: Early September – Mid January
Spring Semester: Late February – Early July
Winter Break: ~6 weeks (mid-January to late February, includes Chinese New Year)
Summer Break: ~8 weeks (early July to early September)

Note: Exact dates vary by 1-2 weeks per college. International students should confirm registration dates with the International Student Office before booking travel.
```

**覆盖条件**：只有当院校发布的具体日历日期显著不同时才覆盖（职业学院很少见）。

**来源/依据**：中国教育部标准学术日历。所有职业学院遵循相同的国家日程框架。

---

### F5 Health Check Requirement 体检要求

| 属性 | 值 |
|------|---|
| **字段ID** | F5 |
| **中文标签** | 体检要求 |
| **Section** | F-Admissions |

**标准答案（英文）**：
```
Required for all international students studying in China longer than 6 months (X1 visa holders).

Option A — Complete before departure: Undergo health examination at a designated hospital in your home country using the Chinese "Foreigner Physical Examination Form" (外国人体格检查表). Must include: blood test, chest X-ray, ECG, and general physical.

Option B — Complete on arrival: Some colleges arrange group health checks at the local Entry-Exit Inspection and Quarantine Bureau within 2 weeks of arrival. Cost: approximately RMB 400-600.

Short-term students (X2 visa, ≤180 days): Health check may not be required. Confirm with institution.

Important: Health check results are valid for 6 months from examination date. Plan timing accordingly.
```

**覆盖条件**：只有当特定院校有独特的体检合作或豁免政策时覆盖（非常罕见）。

**来源/依据**：中国教育部及出入境卫生检疫规定。所有接收国际学生的院校通用。

---

### F6 Age Requirement 年龄要求

| 属性 | 值 |
|------|---|
| **字段ID** | F6 |
| **中文标签** | 年龄要求 |
| **Section** | F-Admissions |

**标准答案（英文）**：
```
Standard: 18–30 years old at time of enrollment.

Details:
• Minimum age: 18 years old (high school diploma required)
• Maximum age: Typically 30 for diploma (大专) programs, 35 for vocational bachelor (职业本科) programs
• Some colleges may accept students up to 35 for specific programs
• Students under 18 may be accepted for Chinese language preparation programs with guardian consent

Note: Age limits are guidelines, not strict legal cutoffs. Individual colleges may be flexible for qualified applicants slightly outside the range.
```

**覆盖条件**：只有当特定院校发布不同的年龄限制时才覆盖（护理或航空等专业可能不同，但不常见）。

**来源/依据**：中国教育部国际学生招生指南。职业学院一致。

---

### E4 Visa Support 签证类型

| 属性 | 值 |
|------|---|
| **字段ID** | E4 |
| **中文标签** | 签证类型 |
| **Section** | E-IntlSvc |

**标准答案（英文）**：
```
X1 Visa — Long-term study visa (>180 days)
• For full degree programs (2-year, 3-year, or 4-year)
• Must convert to Residence Permit within 30 days of arrival
• Required documents: JW201/JW202 form, Admission Notice, health certificate
• Allows multiple entries during study period

X2 Visa — Short-term study visa (≤180 days)
• For Chinese language preparation, short-term exchange, or summer programs
• Single entry, no Residence Permit conversion needed
• Simpler application process

Which visa you need depends on your program duration, not the college. All colleges with international student enrollment license (E1 = "Actively enrolling") can issue the required admission documents for both visa types.

Process: College issues Admission Notice + JW form → Student applies at Chinese embassy/consulate in home country → Visa issued in 5-15 working days.
```

**覆盖条件**：只有当E1="Licensed but not currently enrolling"（可能不发放JW表格）或院校只提供短期项目（仅限X2）时才覆盖。

**来源/依据**：中国出入境管理法。国家政策，所有持证院校相同。

---

### F4 Required Documents 申请材料

| 属性 | 值 |
|------|---|
| **字段ID** | F4 |
| **中文标签** | 申请材料 |
| **Section** | F-Admissions |

**标准答案（英文）**：
```
Standard document checklist for international student application at Chinese vocational colleges:

1. ✅ Valid passport — with at least 12 months remaining validity
2. ✅ High school graduation diploma (or equivalent) — this is the MINIMUM academic requirement for admission to Chinese vocational colleges. Must be officially translated to Chinese or English, and notarized. Equivalent qualifications accepted: senior secondary certificate, O-Level/A-Level, vocational high school diploma, or any nationally-recognized secondary education completion certificate from your home country.
3. ✅ High school academic transcript — officially translated to Chinese or English. Some colleges require a minimum GPA or specific subject grades.
4. ✅ Passport-sized photos — typically 6 photos (white background, 3.5×4.5cm)
5. ✅ Foreigner Physical Examination Form — see Health Check Requirement (F5)
6. ✅ Non-criminal record certificate — from home country police, issued within 6 months
7. ⬜ Bank statement / financial proof — some colleges require proof of funds (~RMB 30,000-50,000 or equivalent)
8. ⬜ HSK certificate — if required by the program (see E10 Chinese Proficiency Requirement)
9. ✅ Application form — completed online or on paper per college instructions
10. ⬜ Study plan / personal statement — some colleges require, especially for scholarship applicants

✅ = Required by nearly all colleges | ⬜ = Required by some colleges

IMPORTANT NOTES:
• All documents in languages other than Chinese or English must be officially translated and notarized.
• Some countries require additional authentication (e.g., apostille or embassy legalization) — check with your local Chinese embassy.
• Students applying for language preparation programs (Year 0) may submit with lower academic records, but will still need the high school diploma for degree program enrollment.
```

**覆盖条件**：只有当特定院校列出额外材料（如艺术专业作品集、护理专业医学认证）或明确放弃第6-7项时才覆盖。

**来源/依据**：教育部国际学生招生标准要求。90%以上职业学院相同。

---

### L2 Credential Verified (CHESICC) 学信网可查

| 属性 | 值 |
|------|---|
| **字段ID** | L2 |
| **中文标签** | 学信网可查 |
| **Section** | L-Credential |

**标准答案（英文）**：
```
Yes — All MOE-accredited vocational colleges issue credentials verifiable through CHESICC (China Higher Education Student Information and Career Center) at www.chsi.com.cn.

What this means for international students:
• Your diploma is officially registered in China's national education database
• Employers and universities worldwide can verify your qualification
• Required for Chinese credential authentication (学历认证) when applying for jobs or further study abroad

Verification process:
1. Graduate receives diploma with unique certificate number
2. Log in to www.chsi.com.cn (English version available)
3. Enter certificate number to verify authenticity
4. Download official verification report if needed for overseas use

Note: This applies to ALL 1,554 colleges in the Alifa database — they are all MOE-accredited institutions from the official Ministry of Education master list.
```

**覆盖条件**：**永不覆盖**。如果院校在我们的数据库中，它就是教育部认可且学信网可查的。任何"No"响应表示数据错误。

**来源/依据**：学信网（CHESICC）——教育部运营。所有教育部认可院校通用。

---

### C15 Post-Diploma Pathway (Zhuanben) 专升本说明

| 属性 | 值 |
|------|---|
| **字段ID** | C15 |
| **中文标签** | 专升本说明 |
| **Section** | C-Programs |

**标准答案（英文）**：
```
Post-Diploma Pathway to Bachelor's Degree (Zhuanben / 专升本)

WHAT IS ZHUANBEN?
Zhuanben (专升本) is China's national pathway for vocational college graduates to upgrade their diploma to a full bachelor's degree. After completing a 3-year vocational diploma, students can continue studying for 2 more years at a partnered university to earn a nationally-recognized bachelor's degree.

ACADEMIC PROGRESSION TIMELINE:
• Year 0 (Optional): Preparatory Chinese language training — for students who need to reach HSK 4 proficiency before starting academic studies.
• Years 1-3: Vocational College Diploma — complete your chosen program at the vocational college. Graduate with a nationally-recognized higher vocational diploma (equivalent to an associate degree).
• Years 4-5: Zhuanben Bachelor's Degree (Top-up) — transfer to a partnered university to complete 2 additional years of study. Graduate with a full bachelor's degree from that university.
• Outcome: Bachelor's degree from a Chinese university, verified via CHESICC (China's national education database).

GENERAL REQUIREMENTS FOR ZHUANBEN TRANSFER:
• Diploma: Valid vocational college diploma (3-year program completed)
• Academic Performance: Minimum 75% GPA average; all courses passed
• Chinese Proficiency: HSK 4 (score 180+) for Chinese-taught bachelor's programs
• English Proficiency: IELTS/TOEFL may be accepted for English-taught bachelor's programs (limited availability)
• Age: Generally under 25 years old at time of application
• Health & Character: Good health certificate; no criminal record
• Admission: Competitive — based on exam scores or academic record (varies by province and receiving university)

IMPORTANT NOTES FOR INTERNATIONAL STUDENTS:
• Not all vocational colleges have Zhuanben partnerships — check with the college's international office for available upgrade pathways.
• The bachelor's upgrade rate (field B5) shows what percentage of this college's graduates successfully transfer — a higher rate indicates stronger academic preparation.
• International students may face additional requirements depending on the receiving university's policies for foreign degree students.
• The Zhuanben bachelor's degree is a full, nationally-recognized degree — identical in status to a degree earned through direct university admission.
• Some colleges also offer overseas degree pathways (e.g., 3+1 or 3+2 programs with universities in Thailand, Malaysia, or other countries) — these may be available — check with the college's international office.
```

---

### K12 Post-Graduation Work & Visa Options 毕业后签证/工作选项

| 属性 | 值 |
|------|---|
| **字段ID** | K12 |
| **中文标签** | 毕业后签证/工作选项 |
| **Section** | K-Outcomes |

**标准答案（英文）**：
```
Post-Graduation Options for International Vocational College Graduates in China

VISA TRANSITION:
Your student visa (X1 or X2) expires upon graduation. To stay in China, you must transition to a different visa type before your current visa expires.

OPTION 1: Employment in China (Work Permit + Z Visa)
• You need a job offer from a Chinese employer willing to sponsor your work permit.
• Vocational diploma holders typically qualify for Category C work permits (limited duration, specific employer).
• Requirements: job offer letter, employer sponsorship, health check, no criminal record.
• Reality check: work permits for vocational diploma holders are more difficult to obtain than for bachelor's/master's graduates. Employers must justify hiring a foreign worker for the role.
• Best prospects: positions in foreign-invested companies, international trade roles, language teaching (with TEFL certificate), or roles specifically requiring your home-country language/cultural expertise.

OPTION 2: Continue Education in China (Upgrade to Bachelor's)
• Transfer to a bachelor's program via Zhuanben (专升本) — see Post-Diploma Pathway (C15).
• Your student visa (X1) continues during further study.
• This is often the most practical path if you want to stay in China long-term, as a bachelor's degree significantly improves work permit eligibility.

OPTION 3: Return Home with Chinese Credential
• Your vocational diploma is verifiable via CHESICC (China's national education database).
• Recognition in your home country depends on bilateral agreements — see Bilateral Degree Recognition (L3).
• Many graduates leverage Chinese language skills (HSK) + technical training for jobs with Chinese companies operating in their home country (BYD, Huawei, CRRC, etc. have operations across Southeast Asia and Africa).

OPTION 4: Transfer to Another Country
• Some colleges have 3+1 or 3+2 partnerships with universities in Thailand, Malaysia, South Korea — check Partner Universities Abroad (E9).
• Your Chinese vocational credential may be recognized for advanced standing in partner institutions.

IMPORTANT NOTES:
• Start planning at least 6 months before graduation — visa transitions take time.
• Consult your college's international student office for guidance specific to your situation.
• Immigration policies change — verify current requirements with your local PSB (Public Security Bureau) exit-entry administration office.
• Having HSK 5+ significantly improves both employment and further study options.
```

---

### L3 Bilateral Degree Recognition 双边学历互认

| 属性 | 值 |
|------|---|
| **字段ID** | L3 |
| **中文标签** | 双边学历互认 |
| **Section** | L-Credential |

**标准答案（英文）**：
```
Bilateral Degree Recognition — How China's Vocational Diplomas Are Recognized Abroad

China has signed bilateral or multilateral education agreements with over 50 countries. Below is the recognition status for Alifa's primary target markets:

THAILAND:
China and Thailand signed a Mutual Recognition Agreement for higher education credentials. Chinese vocational college diplomas (大专) are generally recognized at the diploma/associate degree level. Thai students returning with a Chinese vocational diploma can seek credential evaluation through Thailand's Office of the Higher Education Commission (OHEC). The diploma is typically accepted for employment purposes and may qualify for further study at Thai universities with advanced standing.

INDONESIA:
China-Indonesia education cooperation is governed under bilateral MOUs. Indonesian students can have their Chinese credentials authenticated through the Indonesian Ministry of Education (Kemendikbud). Chinese vocational diplomas are recognized at the diploma level (D3 equivalent). The diploma must be verified via CHESICC and authenticated by the Chinese Ministry of Foreign Affairs and the Indonesian Embassy in Beijing.

PAKISTAN:
China-Pakistan educational exchange falls under CPEC (China-Pakistan Economic Corridor) cooperation frameworks. The Higher Education Commission (HEC) of Pakistan can evaluate Chinese vocational credentials. Recognition is at the diploma level. Students should obtain credential verification from CHESICC before submitting to HEC.

CENTRAL ASIA (Kazakhstan, Uzbekistan, Kyrgyzstan):
Several Central Asian countries have education cooperation agreements with China under the Shanghai Cooperation Organisation (SCO) framework. Credential recognition varies by country — students should contact their national education ministry for specific evaluation procedures.

AFRICAN COUNTRIES:
China has education cooperation MOUs with many African nations. Recognition is handled through each country's national qualification authority. Students should obtain CHESICC verification and Chinese MFA authentication.

FOR ALL COUNTRIES:
• Step 1: Obtain your diploma and CHESICC verification online (学信网 xuexin.com)
• Step 2: Have documents authenticated by the Chinese Ministry of Foreign Affairs
• Step 3: Have documents authenticated by your country's embassy in China
• Step 4: Submit to your home country's credential evaluation authority

Note: Recognition frameworks evolve. Always verify current status with your country's education authority before making decisions based on this information.
```

---

## 使用指南 / How to Use

| 步骤 | 说明 |
|------|------|
| **1. 加载模板** | 这6个模板是预写的英文内容。加载到数据库作为所有1,554所院校的默认值 |
| **2. 覆盖逻辑** | 在Tier 1提取期间，如果LLM返回与模板显著矛盾的响应，标记进行人工审核。只有经过人工验证后才能覆盖模板 |
| **3. 网站显示** | 在每个院校列表页显示模板内容作为默认。如果存在该院校的覆盖值，显示覆盖值。考虑显示两者以保持透明 |
| **4. 成本节省** | 6个模板 × 1,554所院校 = 9,324次API调用消除。按~¥0.02/次，节省约¥186 (~$26)。更重要的是消除了9,324个潜在的幻觉风险点 |
| **5. 更新频率** | 每年审查模板。中国签证政策、教育部要求和学信网流程很少变化，但一旦变化，一个模板更新会立即级联到所有1,554个列表 |
| **6. 翻译说明** | 模板已经用专业英文编写。不需要翻译流程。这些完全绕过Tier 1和Tier 2 |

---

## 难词/难句补充解释 / Glossary

| 术语 | 英文原文 | 中文解释 |
|------|----------|----------|
| **Template / Tier 3 Template** | Tier 3 Universal Template | 通用模板，适用于所有院校的标准答案 |
| **Override** | Override | 覆盖，用特定院校的自定义答案替换模板 |
| **CHESICC / 学信网** | China Higher Education Student Information and Career Center | 中国高等教育学生信息网，教育部运营的学历认证平台 |
| **Zhuanben / 专升本** | Diploma-to-Bachelor Upgrade | 专科升本科的通道 |
| **X1 Visa** | X1 Visa | 长期学习签证（>180天） |
| **X2 Visa** | X2 Visa | 短期学习签证（≤180天） |
| **JW201/JW202** | JW201/JW202 | 来华留学人员签证申请表 |
| **Residence Permit** | Residence Permit | 居留许可 |
| **Work Permit / Z Visa** | Work Permit / Z Visa | 工作许可证/工作签证 |
| **Bilateral Agreement** | Bilateral Agreement | 双边协议 |
| **Mutual Recognition Agreement** | Mutual Recognition Agreement | 互认协议 |
| **CHESICC Verification** | CHESICC Verification | 学信网学历认证 |
| **Apostille** | Apostille | 海牙认证，国际文书认证方式 |
| **Advanced Standing** | Advanced Standing | 学分承认，插班学习 |
| **Category C Work Permit** | Category C Work Permit | C类工作许可，面向专业技术工人的工作签 |

---

## 与其他文档的关系

| 文档 | 关系 |
|------|------|
| 01_Card View Spec | 卡片显示模板内容作为默认值 |
| 02_Prompt Master | Tier 3字段不需要API调用，完全绕过02 |
| 03_China LLM Extraction | 这些字段不需要LLM提取 |
| 04_Fees Extraction | J5是Fees Extraction的一部分 |
