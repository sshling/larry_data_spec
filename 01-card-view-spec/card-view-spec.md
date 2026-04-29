# 01_Card View Spec 卡片视图规范

## 文件意图 / Purpose

本规范定义了 **Alifa Education 职业学院搜索结果卡片** 的设计标准。

- **目标平台（Target platform）**：Alifa Education 职业学院 listing 平台（收录1,554所学院）
- **核心目标（Core goal）**：国际学生在 **3秒内** 通过卡片获取关键信息，回答5个核心问题：
  - "Can I go?" —— 我能去吗？（招生状态、语言要求）
  - "Can I afford it?" —— 我负担得起吗？（费用）
  - "Where is it?" —— 在哪里？（城市、地点）
  - "What can I study?" —— 我能学什么？（专业）
  - "Is it good? Is it right for me?" —— 学校好不好？适不适合我？（质量评级）

---

## 目标受众 / Target Audience

- **主要用户（Primary users）**：国际学生（17-25岁，非英语母语者）
  - "International students (17-25, non-native English speakers)"
- **次要用户（Secondary users）**：教育中介、家长
  - "Education agents, parents"
- **主要市场（Primary markets）**：
  - Thailand（泰国）
  - Indonesia（印度尼西亚）
  - Pakistan（巴基斯坦）
  - Central Asia（中亚）
  - Africa（非洲）

---

## 卡片线框图 / CARD WIREFRAME

```
┌──────────────────────────────────────────────────────────────────────┐
│                                                                      │
│  [LOGO]  Chongqing Hailian Vocational Technical College    ★★★      │
│          重庆海联职业技术学院                                          │
│                                                                      │
│  ┌────────┐  ┌──────────────────┐  ┌──────────────────────┐         │
│  │ Public │  │ Actively Enrolling│  │ No Chinese Required │         │
│  └────────┘  └──────────────────┘  └──────────────────────┘         │
│                                                                      │
│  📍 Chongqing · Tier 2 City              🏫 Medium (6,100 students) │
│                                                                      │
│  🎓 Aviation · Automotive · Hospitality                              │
│                                                                      │
│  💰 ~¥28,000/yr ($3,900)    🕌 Halal    👥 12 intl students        │
│                                                                      │
│                     [ Enquire via Alifa ]                             │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 逐槽位（Slot）详细说明

### SLOT 1: HEADER（头部区域）

#### 1a Logo（校徽）

- **字段ID（Field ID）**：A10
- **数据库列名（DB Column）**：logo_url
- **渲染规则（Render Rule）**：
  - Display as 48×48px rounded square.
    —— 显示为 48×48像素 的圆角方形
  - If NULL: show generated placeholder with first letter of A1 on colored background (hash college name for consistent color).
    —— 如果为空（NULL）：显示由院校名首字母生成的占位图，用院校名hash生成一致颜色
- **示例输出（Example Output）**：[image]
- **优先级（Priority）**：Must（必须）

#### 1b College Name EN（英文校名）

- **字段ID（Field ID）**：A1
- **数据库列名（DB Column）**：name_en
- **渲染规则（Render Rule）**：
  - Primary text. 16-18px bold.
    —— 主要文字，16-18像素粗体
  - Truncate with "..." if > 45 chars.
    —— 超过45个字符（45 chars）时截断显示"..."
  - Full name on hover tooltip.
    —— 鼠标悬停时显示完整名称（tooltip=悬浮提示框）
- **示例输出（Example Output）**：Chongqing Hailian Vocational Technical College
- **优先级（Priority）**：Must（必须）

#### 1c College Name ZH（中文校名）

- **字段ID（Field ID）**：A2
- **数据库列名（DB Column）**：name_zh
- **渲染规则（Render Rule）**：
  - Secondary text. 12px regular, grey.
    —— 次要文字，12像素常规字体，灰色
  - Helps agents verify the correct college.
    —— 帮助中介确认正确的院校
- **示例输出（Example Output）**：重庆海联职业技术学院
- **优先级（Priority）**：Must（必须）

#### 1d Quality Rating（质量评级）

- **字段ID（Field ID）**：B0
- **数据库列名（DB Column）**：quality_rating
- **渲染规则（Render Rule）**：
  - Display as filled/unfilled stars (1-5).
    —— 显示1-5颗星级（实心/空心）
  - If NULL: hide stars entirely, don't show empty stars.
    —— 如果为空：完全隐藏，不要显示空星级
- **示例输出（Example Output）**：★★★☆☆
- **优先级（Priority）**：Must（必须）

---

### SLOT 2: BADGE ROW（徽章行，最多4个标签）

#### 2a Public / Private（公立/私立）

- **字段ID（Field ID）**：A6
- **数据库列名（DB Column）**：governance_type
- **渲染规则（Render Rule）**：
  - Pill badge.
    —— 药丸形状的徽章
  - Values（值）：
    - "Public"（蓝色背景 blue bg）
    - "Private"（灰色背景 grey bg）
    - "Sino-Foreign"（紫色背景 purple bg）
  - If "Unknown": hide.
    —— 如果是"Unknown"（未知）：隐藏
- **示例输出（Example Output）**：Public
- **优先级（Priority）**：Must（必须）

#### 2b Enrollment Status（招生状态）

- **字段ID（Field ID）**：E1
- **数据库列名（DB Column）**：intl_enrollment_status
- **渲染规则（Render Rule）**：
  - "Actively Enrolling"（绿色徽章 = 正在招生）
    —— green pill
  - "Licensed — Not Currently Enrolling"（琥珀色徽章，显示为"Not Enrolling"）
    —— amber pill, show as "Not Enrolling"
  - "Not Licensed" → **HIDE ENTIRE CARD**（隐藏整个卡片）
    —— **重要！这是拦截点**
  - "Unknown"（灰色徽章，显示为"Status Unknown"）
    —— grey pill, show as "Status Unknown"
- **示例输出（Example Output）**：Actively Enrolling
- **优先级（Priority）**：Must（必须）

#### 2c Language Req.（语言要求）

- **字段ID（Field ID）**：E10
- **数据库列名（DB Column）**：chinese_proficiency_req
- **渲染规则（Render Rule）**：
  - "No Chinese Required"（绿色徽章，如果 E10=4）
    —— green pill, if E10=4
  - "HSK 3"（琥珀色徽章）
    —— amber
  - "HSK 4+"（红色徽章 = 需要较高中文水平）
    —— red
  - "Depends on Program"（灰色徽章 = 因项目而异）
    —— grey
  - "Unknown"（灰色徽章）
    —— grey
  - **This is the #1 practical question for 80% intl students.**
    —— 这是80%国际学生最关心的实际问题！
- **示例输出（Example Output）**：No Chinese Required
- **优先级（Priority）**：Must（必须）

#### 2d **NEW**: Upgrade Rate（升学率）

- **字段ID（Field ID）**：B5
- **数据库列名（DB Column）**：bachelor_upgrade_rate
- **渲染规则（Render Rule）**：
  - **ENHANCEMENT (v3.0)** —— v3.0增强功能
  - If B5 ≥ 30%: show "↑ {B5}% to Bachelor's"（绿色徽章）
    —— 如果升学率≥30%：显示"↑ {B5}% to Bachelor's"（绿色徽章）
    - "↑" = 上升箭头符号
    - "to Bachelor's" = 升本科
  - If B5 < 30% or NULL: hide badge.
    —— 如果升学率<30%或为空：隐藏徽章
  - Do not show low rates — absence is the signal.
    —— 不要显示低升学率——没有这个徽章反而是信号
- **示例输出（Example Output）**：↑ 45% to Bachelor's
- **优先级（Priority）**：Should（建议）

---

### SLOT 3: LOCATION + SIZE（位置与规模，单行显示）

#### 3a City + Province（城市+省份）

- **字段ID（Field ID）**：G2, G1
- **数据库列名（DB Column）**：city, province
- **渲染规则（Render Rule）**：
  - Format: "{City}, {Province}"
    —— 格式："{城市}, {省份}"
  - but if city = province (e.g., Chongqing, Chongqing), show just "{City}".
    —— 但如果城市=省份（如重庆，重庆），只显示"{城市}"
  - Prefix with 📍 or pin icon.
    —— 前方加📍或针图标
- **示例输出（Example Output）**：📍 Chongqing
- **优先级（Priority）**：Must（必须）

#### 3b City Tier（城市等级）

- **字段ID（Field ID）**：G8
- **数据库列名（DB Column）**：city_tier
- **渲染规则（Render Rule）**：
  - Show after a · separator.
    —— 在 · 分隔符后显示
  - Values（值）：
    - "Tier 1 City" —— 一线城市
    - "Tier 2 City" —— 二线城市
    - "Tier 3 City" —— 三线城市
    - "Tier 4+ City" —— 四线及以下城市
  - If unknown: hide.
    —— 如果未知：隐藏
  - **Context for designers**: Tier 1 = Beijing/Shanghai (big, expensive, cosmopolitan).
    —— **设计背景说明**：Tier 1 = 北京/上海（大城市、高消费、国际化）
  - Tier 4+ = small town (cheap, limited English environment).
    —— Tier 4+ = 小城镇（便宜、英语环境有限）
  - Students use this to set lifestyle expectations.
    —— 学生据此设定生活期望
- **示例输出（Example Output）**：· Tier 2 City
- **优先级（Priority）**：Should（建议）

#### 3c Institution Size（院校规模）

- **字段ID（Field ID）**：I8, I1
- **数据库列名（DB Column）**：inst_size, total_students
- **渲染规则（Render Rule）**：
  - Right side of line: "{I8} ({I1} students)"
    —— 行右侧："{I8} ({I1} students)"
  - I8 values（I8值）：
    - "Small" —— 小型
    - "Medium" —— 中型
    - "Large" —— 大型
    - "Extra Large" —— 超大型
  - If I1 is NULL, show I8 alone without count.
    —— 如果I1为空，只显示I8不带人数
  - If both NULL: hide.
    —— 如果两者都为空：隐藏
  - Prefix with 🏫 icon.
    —— 前方加🏫图标
- **示例输出（Example Output）**：🏫 Medium (6,100 students)
- **优先级（Priority）**：Should（建议）

---

### SLOT 4: PROGRAM TAGS（专业标签）

#### 4a Specialization Tags（专业标签）

- **字段ID（Field ID）**：A9 or C2
- **数据库列名（DB Column）**：subject_spec or programs
- **渲染规则（Render Rule）**：
  - Two rendering approaches（两种渲染方式）:

  - **SIMPLE (recommended for v1)**: Show A9 (Subject Specialization) as a single tag pill.
    —— **简单模式（v1推荐）**：将A9（专业 specialization）显示为单个标签药丸
  - Values from Enum Mappings: "Science & Technology", "Comprehensive", "Medical & Health", etc.
    —— 值来自Enum Mappings："Science & Technology"（科技）、"Comprehensive"（综合）、"Medical & Health"（医疗卫生）等

  - **RICH (v2 upgrade)**: Extract top 3 program names from C2 (Program Directory) and show as pill tags.
    —— **丰富模式（v2升级）**：从C2（专业目录）提取前3个专业名称显示为药丸标签
  - Use standardized names from Program Taxonomy tab.
    —— 使用Program Taxonomy中的标准化名称

  - Prefix with 🎓 icon.
    —— 前方加🎓图标
  - Max 3 tags. If > 3: show 2 + "+N more".
    —— 最多3个标签。若超过3个：显示2个 + "+N more"（+N 更多）
- **示例输出（Example Output）**：🎓 Aviation · Automotive · Hospitality
- **优先级（Priority）**：Must（必须）

#### 4b **NEW**: TVET Cooperation Badge（TVET合作徽章）

- **字段ID（Field ID）**：D7, D8
- **数据库列名（DB Column）**：luban_workshop, tvet_programs
- **渲染规则（Render Rule）**：
  - **ENHANCEMENT (v3.0)** —— v3.0增强功能
  - **CONDITIONAL**: If D7 (Luban Workshop) has data: show "Luban Workshop" gold badge.
    —— **条件渲染**：如果D7（Luban Workshop 鲁班工坊）有数据：显示"Luban Workshop"金色徽章
  - If D8 has data: show program name (e.g., "Silk Road Institute") as teal badge.
    —— 如果D8有数据：显示项目名称（如"Silk Road Institute"）作为青色徽章
  - Signals strong international cooperation.
    —— 表示强劲的国际合作
  - Most colleges: no badge (absence is normal).
    —— 大部分院校：没有徽章（这是正常的）
- **示例输出（Example Output）**：Luban Workshop
- **优先级（Priority）**：Nice（锦上添花）

---

### SLOT 5: DECISION ROW（决策行：费用·负担能力·清真·社群）

#### 5a Year 1 Cost（第一年费用）

- **字段ID（Field ID）**：J7a
- **数据库列名（DB Column）**：year1_total_degree
- **渲染规则（Render Rule）**：
  - Format: "~¥{RMB}/yr (${USD})"
    —— 格式："~¥{人民币}/yr (${美元})"
  - Use J7a (Degree Program Year 1 Total).
    —— 使用J7a（学位项目第一年总费用）
  - Show RMB primary (students will see this on invoices). USD in parentheses for quick comparison.
    —— 人民币为主要显示（学生将在发票上看到）。美元放括号内便于快速对比
  - If J7a is NULL: show "Contact for pricing".
    —— 如果J7a为空：显示"Contact for pricing"（联系询价）
  - If J7a is a range: show midpoint with ~ prefix.
    —— 如果J7a是一个范围：显示中间值并加~前缀
  - Prefix with 💰 icon. Bold the number — this is the #2 decision factor.
    —— 前方加💰图标。数字加粗——这是第2大决策因素
- **示例输出（Example Output）**：💰 ~¥28,000/yr ($3,900)
- **优先级（Priority）**：Must（必须）

#### 5b **NEW**: Affordability（可负担性）

- **字段ID（Field ID）**：J6
- **数据库列名（DB Column）**：regional_cost_level
- **渲染规则（Render Rule）**：
  - **ENHANCEMENT (v3.0)** —— v3.0增强功能
  - Badge next to Year 1 Cost (5a).
    —— 显示在第一年费用（5a）旁边的徽章
  - J6 enum 1-5:
    - val 1-2 = green "Affordable"（绿色 = 可负担）
    - val 3 = grey "Average Cost"（灰色 = 平均费用）
    - val 4-5 = amber "Premium"（琥珀色 = 高端）
  - Gives regional context to raw price.
    —— 为原始价格提供区域背景
  - If J6=NULL: hide badge.
    —— 如果J6为空：隐藏徽章
- **示例输出（Example Output）**：Affordable
- **优先级（Priority）**：Should（建议）

#### 5c Halal Indicator（清真指示）

- **字段ID（Field ID）**：H1
- **数据库列名（DB Column）**：halal_food
- **渲染规则（Render Rule）**：
  - **CONDITIONAL — only show if H1 = 1 or H1 = 2.**
    —— **条件渲染**——只有当H1=1或H1=2时才显示

  - H1=1: Show 🕌 + "Halal canteen" (stronger signal)
    —— H1=1：显示🕌 + "Halal canteen"（更强信号 = 专用清真食堂）
  - H1=2: Show 🕌 + "Halal options" (lighter signal)
    —— H1=2：显示🕌 + "Halal options"（较弱信号 = 有清真选项）
  - H1=3,4,5 or NULL: **HIDE entirely** — don't show "No halal" (negative framing)
    —— H1=3,4,5或空：**完全隐藏**——不要显示"No halal"（负面表述）

  - **WHY ON CARD**: Indonesia (270M), Malaysia (33M), Pakistan (230M) = largest target markets are majority Muslim.
    —— **为什么显示在卡片上**：印度（2.7亿）、马来西亚（3300万）、巴基斯坦（2.3亿）是最大目标市场，均为穆斯林主体
  - A halal icon saves them from clicking 500 listings.
    —— 清真图标让他们不用点击500个listing
  - Non-Muslim students ignore it — zero downside.
    —— 非穆斯林学生忽略即可——零副作用
- **示例输出（Example Output）**：🕌 Halal
- **优先级（Priority）**：Should（建议）

#### 5d Intl Student Count（国际生数量）

- **字段ID（Field ID）**：E2
- **数据库列名（DB Column）**：intl_student_count
- **渲染规则（Render Rule）**：
  - **CONDITIONAL display logic** —— 条件显示逻辑

  - E2 > 0: Show "👥 {E2} intl students" (comfort signal — "you won't be alone")
    —— E2 > 0：显示"👥 {E2} intl students"（舒适信号——"你不会孤单"）
  - E2 = 0: Show "👥 New to intl students" (positive framing — pioneer opportunity)
    —— E2 = 0：显示"👥 New to intl students"（正面表述——先驱机会）
  - E2 = NULL: Show "👥 Intl students welcome" (if E1=1) or hide (if E1≠1)
    —— E2 = 空：若E1=1则显示"👥 Intl students welcome"，否则隐藏

  - This is a soft conversion signal.
    —— 这是软转化信号
  - A student is more likely to enquire about a college with "45 intl students" than one with no count.
    —— 比起没有人数的院校，学生更倾向于咨询显示"45 intl students"的院校
- **示例输出（Example Output）**：👥 12 intl students
- **优先级（Priority）**：Nice（锦上添花）

---

### SLOT 6: CALL TO ACTION（行动号召）

#### 6a Enquire Button（咨询按钮）

- **字段ID（Field ID）**：M6
- **数据库列名（DB Column）**：enquire_url
- **渲染规则（Render Rule）**：
  - Primary CTA button: "Enquire via Alifa"
    —— 主要CTA按钮："Enquire via Alifa"（通过Alifa咨询）
  - URL: https://alifa.edu/enquire/{A4_moe_code}
    —— 链接：https://alifa.edu/enquire/{A4_moe_code}
  - On click: open enquiry form pre-filled with college name + code.
    —— 点击：打开预填院校名称和代码的咨询表单
  - Track: click event with college_id for conversion analytics.
    —— 追踪：点击事件需携带college_id用于转化分析

  - Button style: Full-width, prominent color (brand primary). Rounded corners.
    —— 按钮样式：全宽、醒目颜色（品牌主色）、圆角
- **示例输出（Example Output）**：[ Enquire via Alifa ]
- **优先级（Priority）**：Must（必须）

#### 6b Save / Compare（收藏/对比）

- **字段ID（Field ID）**：—
- **数据库列名（DB Column）**：—
- **渲染规则（Render Rule）**：
  - Secondary actions: heart icon (save to shortlist), checkbox (add to compare).
    —— 次要操作：心形图标（收藏到候选清单）、复选框（加入对比）
  - Subtle placement — do not compete with primary CTA.
    —— 放置含蓄——不要与主要CTA竞争
  - Heart: top-right corner of card.
    —— 心形：卡片右上角
  - Compare checkbox: bottom-left of card.
    —— 对比复选框：卡片左下角
- **示例输出（Example Output）**：♡ | ☐
- **优先级（Priority）**：Nice（锦上添花）

---

## 卡片状态 / CARD STATES

| 状态（State） | 条件（Condition） | 行为（Behavior） |
|---------------|-------------------|------------------|
| **Hidden（隐藏）** | E1 = 3（Not Licensed = 未获许可） | Card does NOT render in search results. Filter at query level.<br>—— 卡片不在搜索结果中渲染。在查询层面过滤 |
| **Greyed Out（灰显）** | E1 = 2（Licensed, Not Enrolling = 已获许可但不招生） | Card renders but visually muted (40% opacity). Badge shows "Not Enrolling" in amber. Still clickable for information.<br>—— 卡片渲染但视觉淡化（40%透明度）。徽章显示"Not Enrolling"（琥珀色）。仍可点击查看信息 |
| **Active（激活）** | E1 = 1（Actively Enrolling = 正在招生） | Full card, all elements visible, CTA prominent.<br>—— 完整卡片，所有元素可见，CTA突出 |
| **Skeleton（骨架屏）** | Data loading = 数据加载中 | Placeholder shimmer animation for each slot. Logo = grey circle, name = grey bar, badges = grey pills.<br>—— 每个槽位显示占位符闪烁动画。Logo=灰色圆形，name=灰色条，badges=灰色药丸 |
| **Incomplete（不完整）** | N4 (Profile Completeness) < 50% | Card renders normally but add subtle "Limited info" label. Student can still click through.<br>—— 卡片正常渲染但添加含蓄的"Limited info"（信息有限）标签。学生仍可点击查看 |

---

## 响应式行为 / RESPONSIVE BEHAVIOR

| 断点（Breakpoint） | 布局（Layout） | 可见槽位（Slots Visible） |
|-------------------|----------------|--------------------------|
| Desktop（桌面）≥1024px | 3-column grid（三列网格） | All 6 slots. Card width ~350px.<br>—— 全部6个槽位。卡片宽度约350px |
| Tablet（平板）768-1023px | 2-column grid（两列网格） | All 6 slots. Card width ~340px.<br>—— 全部6个槽位。卡片宽度约340px |
| Mobile（手机）< 768px | 1-column stack（单列堆叠） | All 6 slots. Full width. CTA sticks to bottom of viewport as student scrolls cards.<br>—— 全部6个槽位。全宽。CTA固定在视口底部（学生滚动卡片时） |
| Compact mode（紧凑模式） | List view toggle（列表视图切换） | Show only: Logo + Name + Stars + City + Cost + CTA. Single-row horizontal layout. For power users scanning fast.<br>—— 只显示：Logo + Name + Stars + City + Cost + CTA。单行水平布局。适用于快速扫描的高级用户 |

---

## 搜索过滤器 / SEARCH FILTERS THAT MAP TO CARD FIELDS

| 过滤器（Filter） | 字段（Field） | 类型（Type） | 值（Values） |
|------------------|---------------|--------------|--------------|
| Budget Range（预算范围） | J7a | Slider（滑块） | ¥10,000 — ¥80,000/year |
| City / Province（城市/省份） | G2, G1 | Multi-select dropdown（多选下拉） | All 31 provinces + top 50 cities（全部31个省 + 前50城市） |
| City Tier（城市等级） | G8 | Checkbox（复选框） | Tier 1 / Tier 2 / Tier 3 / Tier 4+ |
| Program Area（专业领域） | A9 | Multi-select（多选） | 11 specializations from Enum Mappings |
| Specific Program（具体专业） | C2 | Search autocomplete（搜索自动完成） | 187 programs from Program Taxonomy |
| Chinese Required?（需要中文？） | E10 | Checkbox | No requirement / HSK 1-3 / HSK 4+ |
| Quality Rating（质量评级） | B0 | Star slider（星级滑块） | ★ minimum — ★★★★★ |
| Public / Private（公立/私立） | A6 | Toggle（开关） | Public / Private / Both |
| Halal Available（清真餐饮） | H1 | Toggle | Yes / Any |
| Has Intl Students（有国际生） | E2 | Toggle | Yes (E2>0) / Any |
| Scholarships（奖学金） | E5 | Toggle | Available / Any |
| Institution Size（院校规模） | I8 | Checkbox | Small / Medium / Large / Extra Large |
| **NEW**: Affordability（可负担性） | J6 | Checkbox | Affordable (1-2) / Average (3) / Premium (4-5) |

---

## 排序选项 / SORT OPTIONS

| 排序（Sort） | 字段（Field） | 方向（Direction） | 默认？（Default?） |
|--------------|---------------|-------------------|-------------------|
| Relevance（相关性） | — | — | Yes（默认） |
| Cost: Low to High（费用：从低到高） | J7a | ASC（升序） | |
| Cost: High to Low（费用：从高到低） | J7a | DESC（降序） | |
| Quality Rating（质量评级） | B0 | DESC（降序） | |
| Most Intl Students（最多国际生） | E2 | DESC | |
| Institution Size（院校规模） | I1 | DESC | |
| City Tier（城市等级） | G8 | ASC（Tier 1优先） | |
| **NEW**: Upgrade Rate（升学率） | B5 | DESC（最高优先） | |

---

## 数据来源参考 / DATA SOURCE REFERENCE

Where each card field comes from —— 每个卡片字段的数据来源

| 卡片字段（Card Field） | 字段ID（Field ID） | 来源Tab（Source Tab） | 来源类型（Source Type） | 提取层级（Extraction Tier） | 枚举？（Enum?） | 备注（Notes） |
|------------------------|-------------------|----------------------|-------------------------|---------------------------|----------------|--------------|
| Logo | A10 | Backend Fields | SCRAPE（爬取） | — | No | Web scraper from college website（从院校网站爬取） |
| Name (EN) | A1 | China LLM Extraction | LLM | Tier 1 Route B | No | English with terminology hints（英文，带术语提示） |
| Name (ZH) | A2 | Backend Fields | DATABASE | — | No | From MOE master list（来自教育部主列表） |
| **Quality Rating（质量评级）** | **B0** | Backend Fields | COMPUTED（计算） | — | No | Calculated from B1 (Double High) + B4 (Provincial) + B5 (Upgrade Rate)<br>**由三部分计算：B1（双高）+B4（省级）+B5（升学率）** |
| Public / Private | A6 | China LLM Extraction | LLM | Tier 1 Route A | YES → Enum Mappings | Integer → English via lookup（整数→通过查找转换为英文） |
| Enrollment Status | E1 | China LLM Extraction | LLM | Tier 1 Route A | YES → Enum Mappings | Integer → English via lookup |
| Language Req. | E10 | China LLM Extraction | LLM | Tier 1 Route A | YES → Enum Mappings | Integer → English via lookup |
| City | G2 | China LLM Extraction | LLM | Tier 1 Route B | No | English city name |
| Province | G1 | Backend Fields | DATABASE | — | No | From MOE list → province lookup |
| City Tier | G8 | Backend Fields | COMPUTED | — | No | Lookup from G2 |
| Institution Size | I8 | Backend Fields | COMPUTED | — | No | Derived from I1 enrollment |
| Total Students | I1 | China LLM Extraction | LLM | Tier 1 Route A | No | Integer |
| Specialization | A9 | China LLM Extraction | LLM | Tier 1 Route A | YES → Enum Mappings | Integer → English via lookup |
| Year 1 Cost | J7a | Fees Extraction | COMPUTED | Fees | No | J2a+J3+J5+J9m×10 |
| Halal | H1 | China LLM Extraction | LLM | Tier 1 Route A | YES → Enum Mappings | Show only if H1=1 or H1=2 |
| Intl Count | E2 | China LLM Extraction | LLM | Tier 1 Route A | No | Integer or NULL |
| CTA URL | M6 | Backend Fields | COMPUTED | — | No | Generated from A4 |
| **NEW**: Upgrade Rate | B5 | China LLM Extraction | LLM | Tier 1 Route A | No (%) | v3.0 addition. Integer 0-100. Show as badge if ≥30%. |
| **NEW**: Affordability | J6 | regional_cost_level | — | — | — | v3.0 addition. |
| **NEW**: TVET Badge (Luban) | D7 | China LLM Extraction | LLM | Tier 1 Route B | No | v3.0 addition. Conditional — only if college has Luban Workshop. |
| **NEW**: TVET Badge (Other) | D8 | China LLM Extraction | LLM | Tier 1 Route C | No | v3.0 addition. Silk Road Institute, Zheng He, etc. |

---

## v3.0 更新日志 / v3.0 CHANGELOG (April 2026)

### 架构简化 / Architecture Simplified
- 3-tier → 2-tier（Claude/GPT tier eliminated）
  —— 3层 → 2层（消除了 Claude/GPT 层）

### B0公式更新 / B0 Formula Updated
- Now B1 (Double High) + B4 (Provincial) + B5 (Upgrade Rate)
  —— 现在由 B1（双高）+B4（省级）+B5（升学率）计算

### 新增槽位 / NEW Slots
- **NEW Slot 2d**: B5 Bachelor's Upgrade Rate badge (green pill if ≥30%)
  —— B5 升本科升学率徽章（若≥30%则绿色药丸）
- **NEW Slot 4b**: D7/D8 TVET Cooperation badges (Luban Workshop, Silk Road Institute)
  —— D7/D8 TVET合作徽章（Luban Workshop, Silk Road Institute）
- **NEW Slot 5b**: J6 Regional Cost Level / Affordability badge (green/grey/amber)
  —— J6 区域费用等级/可负担性徽章（绿色/灰色/琥珀色）

### 新增过滤器 / NEW Filter
- J6 Affordability (Affordable / Average / Premium)
  —— J6 可负担性（可负担/平均/高端）

### 新增排序 / NEW Sort
- B5 Upgrade Rate (highest first)
  —— B5 升学率（最高优先）

### 数据字段变化 / Card Fields Changed
- Card fields: 17 → 20 (+B5, +J6, +D7/D8)
  —— 卡片字段：17 → 20（+B5, +J6, +D7/D8）

### 字段清理 / Field Cleanup
- CSC references removed (not applicable to vocational colleges)
  —— 移除了CSC references（不适用于职业学院）
- Removed fields confirmed not on card: B2, B3, C13, E15, E16, K13, L1, L4, L5
  —— 确认从卡片移除的字段：B2, B3, C13, E15, E16, K13, L1, L4, L5

---

## 难词/难句补充解释 / Glossary

| 术语/句子 | 英文原文 | 中文解释 |
|-----------|----------|----------|
| **Vocational College** | Vocational College / 职业技术学院 | 提供职业技能培训的院校，与学术型大学不同 |
| **Listing Platform** | Listing Platform | 列表平台/目录平台，类似于"大众点评"但用于院校信息展示 |
| **Wireframe** | Wireframe | 线框图，指产品设计的低保真原型，只展示布局结构不涉及视觉设计 |
| **Slot** | Slot | 槽位，指卡片上某个固定区域/位置，每个槽位显示特定信息 |
| **Badge / Pill** | Badge / Pill | 徽章/药丸，指小标签样式的UI元素，通常用于状态标识 |
| **CTA (Call to Action)** | Call to Action | 行动号召，指引导用户进行特定操作（如点击按钮）的设计元素 |
| **Tier 1/2/3/4 City** | City Tier | 中国城市等级划分：Tier 1（北京、上海）> Tier 2（省会城市）> Tier 3 > Tier 4+ |
| **HSK 1-4** | HSK (Hanyu Shuiping Kaoshi) | 汉语水平考试，数字代表等级，HSK 4表示较高中文水平要求 |
| **Zhuanben / 专升本** | Zhuanben | 专升本，专科学生升入本科的通道，是职业学院学生的重要升学途径 |
| **Luban Workshop / 鲁班工坊** | Luban Workshop | 中国职业教育的国际合作项目，在海外设立的职业培训基地 |
| **TVET** | TVET (Technical and Vocational Education and Training) | 技术与职业教育培训 |
| **MOE Code** | MOE Code (Ministry of Education) | 教育部代码，中国院校在教育部的唯一标识代码 |
| **Double High / 双高** | Double High | "双高计划"，中国高水平高职学校和专业建设计划 |
| **Skeleton / Skeleton Screen** | Skeleton Screen | 骨架屏，数据加载时显示的占位符动画，给用户加载中的视觉反馈 |
| **v3.0** | version 3.0 | 版本号，本规范为2026年4月更新的第3版 |
| **Route A / Route B / Route C** | Route A / B / C | 路由A/B/C，指LLM提取数据的不同处理路径或优先级 |
| **SCRAPE** | Scrape | 爬取，指从网站自动抓取数据 |
| **COMPUTED** | Computed | 计算值，指由其他字段计算衍生出的数据，非直接存储 |
| **Enum Mappings** | Enum Mappings | 枚举映射表，将数字代码转换为可读文本的对应关系表 |
| **Halal / 清真** | Halal | 符合伊斯兰教律法的食品/餐饮，穆斯林群体必须食用清真食品 |
| **Soft conversion signal** | Soft Conversion Signal | 软转化信号，指间接促进用户做出决策的因素，不是直接号召行动 |
| **Tooltip** | Tooltip | 悬浮提示框，鼠标悬停时显示的提示信息 |
| **Shimmer** | Shimmer | 闪光/闪烁动画，骨架屏加载时的视觉效果 |
| **Profile Completeness** | Profile Completeness | 个人资料完整度 |
| **Ascending / DESC** | ASC / DESC | 升序/降序排列 |
| **Conditional rendering** | Conditional Rendering | 条件渲染，根据数据条件决定是否显示 |
| **Pre-filled** | Pre-filled | 预填，表单预先填充好的数据 |
| **Conversion analytics** | Conversion Analytics | 转化分析，追踪用户行为的分析 |
| **Breakpoint** | Breakpoint | 断点，响应式设计中的布局切换点 |
| **Grid** | Grid | 网格，CSS Grid布局 |
| **Viewport** | Viewport | 视口，用户可见的屏幕区域 |

---

## B0 Quality Rating 计算公式详解

B0（质量评级）的计算公式：

**B0 = B1（双高）+ B4（省级）+ B5（升学率）**

| 组成部分 | 字段ID | 含义 | 说明 |
|----------|--------|------|------|
| **B1 - Double High** | B1 | 双高计划 | "Double High Plan"双高计划，中国高水平高职学校和专业建设计划。入选双高计划的院校通常是国家级优质院校 |
| **B4 - Provincial** | B4 | 省级荣誉 | 省级评估或荣誉，可能代表该院校在省级评估中的表现 |
| **B5 - Upgrade Rate** | B5 | 升学率 | 学生通过专升本升入本科的比例，是学业通道强弱的重要指标 |

**⚠️ 问题**：这三个维度是直接相加还是有权重？是否有归一化处理？公式中没有说明。

**计算来源**：此字段标记为 COMPUTED（计算值），意味着不是直接从数据库读取，而是通过后端逻辑计算得出。

---
