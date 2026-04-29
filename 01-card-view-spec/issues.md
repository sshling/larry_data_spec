# 01 Card View Spec — Issues

Card view design spec (list card + detail card): field layout, placeholders, badges, and SEO rules. Each issue is one H1 section.

> 1. placeholder：占位符
> 2. badge：徽标/标识
>
> 卡片视图设计规范（列表卡片 + 详情卡片）：字段布局、占位符、徽标及 SEO 规则。

---

# Display filtering rule consistency

- **Stakeholders**: PM | RA | Dev
- **Severity**: High
- **Location**: `02-prompt-master-(fixed)/field-012-b0.md` / `requirements/10-domain/02-enrollment-rules.md`
- **Question**: How to filter schools with terminated enrollment? "Unknown" field presentation is inconsistent across slots. When is "absence" a negative signal vs. harmless?

**Details**

- `intl_enrollment_status=3` (enrollment terminated): should the frontend filter after receiving data, or should the backend exclude at query level?
- "Unknown" handling varies: Slot 2c `E10=Unknown` shows a grey badge, Slot 5c `H1=NULL` hides the entire block — same "unknown" state, different treatment.
- "Absence as a signal" boundary: when does a missing field mean "negative signal" (should display), and when does it mean "not applicable" (should hide)?

> 1. terminated：已终止的
> 2. enrollment：入学/注册
> 3. inconsistent：不一致的
> 4. slot：槽位（UI 中的固定显示区域）
> 5. absence：缺失
> 6. harmless：无害的
>
> 三个子问题：① 招生终止（status=3）的院校应前端隐藏还是后端过滤；② "Unknown"在不同槽位处理不一致（灰色标识 vs 隐藏整块）；③ 字段缺失何时代表"负面信号"、何时代表"不适用"。

**Suggested direction**

- **Filtering**: Backend-level — see `requirements/10-domain/02-enrollment-rules.md`; list query uses `WHERE intl_enrollment_status != 3`; detail page returns 404.
- **Unknown three-tier handling** (for detail page): ① Hide entire section (e.g., H1 marketing account); ② Grey "Unknown" badge (e.g., E10 international enrollment type); ③ Show "No data yet" placeholder (e.g., about_zh). Define rules in `requirements/10-domain/02-display-rules.md` (to be created).
- **Absence semantics**: Binary fields (e.g., has_intl_dorm: yes/no) → absence = hide; additive fields (e.g., scholarship count) → absence = don't render the card block.

> 1. semantics：语义学
> 2. binary：二元的（只有两个值的）
> 3. additive：累加的
>
> 建议后端过滤（WHERE 排除 status=3）；详情页"Unknown"分三档处理（隐藏/灰标/占位符）；缺失语义按字段类型区分——二元字段隐藏，累加字段不渲染。

---

# Rendering and responsive details

- **Stakeholders**: PM | Dev
- **Severity**: Medium
- **Location**: `requirements/40-frontend/`
- **Question**: How to handle v3.0 new fields that are empty in historical data? How to resolve compact-mode Stars vs grid layout conflict?

**Details**

- v3.0 new fields (B5/J6/D7/D8) are empty for existing 1,554 schools. Detail page should: use placeholder, hide block, or show "No data yet"?
- Compact mode: Stars (B0 rating) layout conflicts with 3-column grid.

> 1. rendering：渲染
> 2. responsive：响应式的
> 3. compact mode：紧凑模式
> 4. grid layout：网格布局
>
> v3.0 新字段在现有 1,554 所学校中为空值，需决定详情页处理方式（占位/隐藏/提示）；紧凑模式下 B0 星级评分与三列网格布局冲突。

**Suggested direction**

- **New field fallback**: DDL uses NULL default; frontend `field == null` → `return null` (don't render block); avoid "No data yet" noise.
- **Compact Stars layout**: Owned by design team (Figma); this project implements per design spec.

> 1. fallback：回退方案/降级处理
> 2. DDL (Data Definition Language)：数据定义语言
>
> 新字段回退方案为 DDL 默认 NULL，前端判空则不渲染；紧凑星级布局由设计团队（Figma）负责。

---

# Scoring and sorting

- **Stakeholders**: PM | RA | Dev | Arch
- **Severity**: High
- **Location**: B0 field (`02-prompt-master-(fixed)/field-012-b0.md`) / `requirements/10-domain/01-scoring.md` (to be created)
- **Question**: How does B0 rating formula synthesize from B1/B4/B5? What drives default list sorting? What's the basis for the 30% threshold on C3 badge?

**Details**

- B0 rating: how are B1/B4/B5 weighted, normalized, and mapped to 1-5 stars?
- List page default sort is "Relevance" — what's the actual calculation?
- C3 (graduation advancement rate) green badge at 30% threshold — what's the basis?

> 1. synthesize：综合/合成
> 2. weighted：加权的
> 3. normalized：归一化的
> 4. threshold：阈值
> 5. relevance：相关性
>
> B0 评级公式如何综合 B1/B4/B5（加权、归一化、映射 1-5 星）；列表页默认"相关性"排序的实际算法；C3 升学率 30% 绿色标识阈值的依据。

**Suggested direction**

- **B0 formula**: Align with design/data team before M1; document in `requirements/10-domain/01-scoring.md`. Initial proposal: `B0 = round(0.5*B1 + 0.3*B4 + 0.2*B5_normalized)`, then review.
- **Relevance sort**: V1 default uses `(quality_rating DESC, B5_employment DESC, name_en ASC)` three-stage tie-break; add BM25 weighting when search keywords are introduced.
- **30% threshold**: Retain VCPS original definition (industry benchmark); document as "threshold provided by VCPS, not modified by this project".

> 1. tie-break：并列决胜/打破平局
> 2. benchmark：基准/行业标杆
> 3. BM25：一种信息检索排序算法
>
> B0 公式在 M1 前与设计/数据团队对齐，初始提案为加权公式；相关性排序 V1 用三级决胜（评级→就业→校名），后续引入 BM25 加权；30% 阈值保留 VCPS 原始行业基准定义。

---

# SEO and internationalization

- **Stakeholders**: PM | Dev
- **Severity**: Medium
- **Location**: `requirements/60-acceptance/02-detail-page.md` / `docs/seo/`
- **Question**: What are the CWV numeric targets? How does "45 character truncation" work with mixed CJK/Latin text? Multi-language roadmap beyond zh/en?

**Details**

- Core Web Vitals: no explicit LCP/CLS/INP numeric targets defined for this project's acceptance criteria.
- "45 character truncation": by bytes, Unicode codepoints, or visual width (important for mixed zh/en text)?
- Multi-language roadmap beyond Chinese and English?

> 1. internationalization：国际化
> 2. truncation：截断
> 3. codepoints：码点（Unicode 字符编码单位）
> 4. CWV (Core Web Vitals)：核心网页性能指标
> 5. LCP (Largest Contentful Paint)：最大内容绘制时间
> 6. CLS (Cumulative Layout Shift)：累积布局偏移
> 7. INP (Interaction to Next Paint)：交互到下一次绘制
> 8. acceptance criteria：验收标准
>
> 项目验收标准中未明确 CWV 具体数值指标；"45 字符截断"在中英混排时按字节、码点还是视觉宽度计算尚未定义；中英之外的多语言扩展路线图待定。

**Suggested direction**

- **CWV targets**: Initial version defined in `requirements/60-acceptance/02-detail-page.md` (LCP < 2.5s, CLS < 0.1, INP < 200ms).
- **45-char truncation**: Count by Unicode codepoints, no distinction between CJK and Latin; frontend uses `[...str].slice(0, 45).join('')`.
- **Multi-language**: V1 = zh + en; `i18n_locale` field reserved for extension; Thai/Indonesian in V2.

> 1. distinction：区分
> 2. reserved：预留的
>
> CWV 初始目标写入验收文档（LCP<2.5s, CLS<0.1, INP<200ms）；截断按 Unicode 码点计数，不区分中英字符宽度；V1 仅中英双语，i18n_locale 预留，V2 扩展泰语/印尼语。

---

## Glossary

| Term | Type | Chinese |
|---|---|---|
| absence | vocab | 缺失 |
| acceptance criteria | phrase | 验收标准 |
| additive | vocab | 累加的 |
| badge | vocab | 徽标/标识 |
| benchmark | vocab | 基准/行业标杆 |
| binary | vocab | 二元的 |
| BM25 | abbr | 信息检索排序算法 |
| CLS (Cumulative Layout Shift) | abbr | 累积布局偏移 |
| codepoints | vocab | 码点 |
| compact mode | phrase | 紧凑模式 |
| CWV (Core Web Vitals) | abbr | 核心网页性能指标 |
| DDL (Data Definition Language) | abbr | 数据定义语言 |
| distinction | vocab | 区分 |
| enrollment | vocab | 入学/注册 |
| fallback | vocab | 回退方案 |
| grid layout | phrase | 网格布局 |
| harmless | vocab | 无害的 |
| inconsistent | vocab | 不一致的 |
| INP (Interaction to Next Paint) | abbr | 交互到下一次绘制 |
| internationalization | vocab | 国际化 |
| LCP (Largest Contentful Paint) | abbr | 最大内容绘制时间 |
| normalized | vocab | 归一化的 |
| placeholder | vocab | 占位符 |
| relevance | vocab | 相关性 |
| rendering | vocab | 渲染 |
| reserved | vocab | 预留的 |
| responsive | vocab | 响应式的 |
| semantics | vocab | 语义学 |
| slot | vocab | 槽位 |
| synthesize | vocab | 综合/合成 |
| terminated | vocab | 已终止的 |
| threshold | vocab | 阈值 |
| tie-break | phrase | 并列决胜 |
| truncation | vocab | 截断 |
| weighted | vocab | 加权的 |
