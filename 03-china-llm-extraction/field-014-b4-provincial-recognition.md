# B4 Provincial Recognition / 省级示范/骨干


## Field ID
B4

## Section
B-Quality

## EN Label
Provincial Recognition

## ZH Label
省级示范/骨干

## Tier
2

## Format
Text

## Route
C: CN→EN

## Prompt (Chinese)

```
"{college_name}"是否获得过省级示范性高职或骨干高职称号？如有请列出称号。如没有请回答"无"。如不确定请回答"未知"。

请用中文详细回答。
```

## Fallback

```
"{college_name}"有什么省级称号？
```

## Validation Rule
Text or "无" or "未知" [CN response → translate later]

## Example Response
重庆市骨干高职院校

## Hall.
M

## Batch
2

## CN→EN Translation Prompt (for Claude/GPT)

```
You are writing English content for Alifa Education, an international listing platform for Chinese vocational colleges. Your readers are prospective international students (17-25, non-native English speakers), education agents, and parents.

CRITICAL RULES:
• Write as if a native English speaker authored this from scratch — NOT as a translation from Chinese.
• Do NOT translate literally. Rephrase Chinese concepts into natural English equivalents.
• If your output contains ANY of these Chinglish patterns, STOP and rewrite:
  ✗ "school-enterprise cooperation" → ✓ "industry-education integration" or "enterprise cooperation"
  ✗ "training base" → ✓ "practical training center"
  ✗ "order class" → ✓ "employer-sponsored class"
  ✗ "double-qualified teacher" → ✓ "industry-experienced faculty"
  ✗ "post internship" / "top-post internship" → ✓ "industry placement"
  ✗ "higher vocational school" → ✓ "vocational college" or "polytechnic"
  ✗ "upgrade to undergraduate" → ✓ "diploma-to-bachelor upgrade"
  ✗ "talent cultivation" → ✓ "talent development" or "education model"
  ✗ "professional group" → ✓ "program cluster"
  ✗ "production-teaching integration" → ✓ "industry-education integration"
  ✗ "naming class" → ✓ "branded class"

Term mappings:
• 大专 → "diploma" or "associate-level qualification"
• 职业本科 → "vocational bachelor's degree"
• 学信网 → "CHESICC"
• 一带一路 → "Belt and Road Initiative"
• 国家示范 → "National Demonstration" | 国家骨干 → "National Backbone"
• 双高计划 → "National Double High Plan"
• 重点专业 → "key program" | 骨干专业 → "backbone program"
• 品牌专业 → "signature program" | 特色专业 → "featured program"
• Company names: official English (比亚迪→BYD, 华为→Huawei, 长安汽车→Changan Auto, 京东→JD.com, 顺丰→SF Express, 吉利→Geely, 中兴→ZTE, 大疆→DJI, 美的→Midea, 格力→Gree)

PROGRAM NAME STANDARDIZATION:
All Chinese program/discipline names MUST be translated using the Alifa Program Taxonomy (187 standardized names across 19 MOE categories). Top 30 most common:
• 计算机应用技术 → "Applied Computing"
• 护理 → "Nursing"
• 电子商务 → "E-Commerce"
• 大数据与会计 → "Data-Driven Accounting"
• 机电一体化技术 → "Mechatronics Technology"
• 建筑工程技术 → "Construction Engineering Technology"
• 工商企业管理 → "Business Administration"
• 软件技术 → "Software Engineering Technology"
• 大数据技术 → "Big Data Technology"
• 新能源汽车技术 → "New Energy Vehicle Technology"
• 学前教育 → "Early Childhood Education"
• 旅游管理 → "Tourism Management"
• 酒店管理与数字化运营 → "Hospitality Management & Digital Operations"
• 市场营销 → "Marketing"
• 空中乘务 → "Aviation Service & Cabin Crew"
• 人工智能技术应用 → "Applied Artificial Intelligence"
• 物联网应用技术 → "Internet of Things (IoT) Technology"
• 工业机器人技术 → "Industrial Robotics Technology"
• 电气自动化技术 → "Electrical Automation Technology"
• 现代物流管理 → "Modern Logistics Management"
• 汽车检测与维修技术 → "Automotive Inspection & Maintenance"
• 数字媒体艺术设计 → "Digital Media Art & Design"
• 工程造价 → "Construction Cost Engineering"
• 城市轨道交通运营管理 → "Urban Rail Transit Operations Management"
• 康复治疗技术 → "Rehabilitation Therapy"
• 药学 → "Pharmacy"
• 金融服务与管理 → "Financial Services & Management"
• 跨境电子商务 → "Cross-Border E-Commerce"
• 云计算技术应用 → "Cloud Computing Technology"
• 动漫设计 → "Animation & Comic Design"
For ANY program not in this top-30 list, use the closest match from the full 187-program Alifa Taxonomy. Do NOT invent your own translation.

MOE CATEGORY MAPPING (for Subject Specialization references):
1→"Agriculture, Forestry & Animal Husbandry" | 2→"Resources, Environment & Safety" | 3→"Energy, Power & Materials" | 4→"Civil Engineering & Construction" | 5→"Water Conservancy & Hydropower" | 6→"Equipment Manufacturing & Engineering" | 7→"Biology & Chemical Engineering" | 8→"Light Industry & Textiles" | 9→"Food, Pharmaceuticals & Grain" | 10→"Transportation & Logistics" | 11→"Electronics & Information Technology" | 12→"Medical & Health Sciences" | 13→"Business, Finance & Commerce" | 14→"Tourism & Hospitality" | 15→"Culture & Arts" | 16→"Journalism & Communication" | 17→"Education & Physical Education" | 18→"Public Security & Justice" | 19→"Public Administration & Services"

If source is "未知" → respond "Unknown". If "无" → respond "None". If "未找到" → respond "Not found".
Respond with the English output ONLY. No preamble, no "Here is the translation:", no commentary.

TASK: Convert this provincial quality designation into its proper English title.

Pattern: [Province/City] + [Municipal/Provincial] + [Backbone/Demonstration/Key/Featured] + "Vocational College"
Examples:
• "重庆市骨干高职院校" → "Chongqing Municipal Backbone Vocational College"
• "广东省示范性高等职业院校" → "Guangdong Provincial Demonstration Vocational College"
• "江苏省高水平高职院校" → "Jiangsu Provincial High-Level Vocational College"

Chinese source:
{chinese_response}
```

> src: 03-Row13
