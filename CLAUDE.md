# CLAUDE.md — data-spec 文件命名规范



## 目录定位

本目录存放数据团队 xlsx 源文件解析得到的数据规范产出。每个 series 的源 xlsx 与对应 md 同处一个子目录（如 `02-prompt-master-(fixed)/02_Prompt Master (FIXED).xlsx`）。

每个 series 一个目录，目录名 = 总文件名（不含扩展名）+ 外层序号前缀（如 `02-prompt-master-(fixed)/`），内含：

- 源 xlsx（需求人员给的原始文件，**保持 Excel 原始命名**，不参与重命名规则）
- **总文件** `{topic}.md` —— 概览 + 术语 + 引用子文件
- **字段索引** `field-index.md` —— 该 series 所有字段的快速索引（如有字段）
- **字段文件** `field-{seq}-{fid}[-{topic}].md` —— 单字段详细规范
- **子文档** `sub-{N}-{topic}.md` —— 该 series 的从属说明文档（N 在所在目录内 1-based）

本目录另有两个 series 不来自外部 xlsx，是本项目自产的"总结类"文档：

- `summary-data-contract/` — 数据团队推送 API 的对外契约
- `summary-issues/` — 跨 md 疑问合并清单

---

## 命名规则总表

| 类型 | 形态 | 示例 | 说明 |
|------|------|------|------|
| 总文件（main） | `{topic}.md` | `prompt-master-(fixed).md` | **不带 `0X-` 前缀**——目录名已携带序号；每个 series 仅一个 |
| 字段索引（index） | `field-index.md` | `02-prompt-master-(fixed)/field-index.md` | 与字段文件统一 `field-` 前缀，区别于总文件 |
| 字段文件（field） | `field-{seq}-{fid}[-{topic}].md` | `field-011-b0-quality-rating.md` / `field-090-j2a.md` | `seq` 为全局编号（来自 02 dir 的 `field-index.md`），`fid` 是 Excel 列编号小写 |
| 子文档（sub） | `sub-{N}-{topic}.md` | （命名形如 `sub-1-{topic}.md`） | `N` 在所在目录内 1-based |
| 源 xlsx | 保持 Excel 原始命名 | `02_Prompt Master (FIXED).xlsx` | 不动，不参与改名 |

### 字段文件三位编号

字段文件的 `seq` 是**全局编号**，来源 = `02-prompt-master-(fixed)/field-index.md` 的序号列（001~109），全局唯一。同一字段 ID（如 `a1`）可能在 02 / 03 不同 series 下都有详细文件，但因所在目录不同，路径不冲突。

### field-index.md 列格式

field-index.md 各 series 的 `field-index.md` 统一六列格式：

```
| seq | row num | field ID | 英文名 | 中文名 | Source |
```

- **seq**：全局编号（001~109）
- **row num**：`{NN}R{M}` 格式，其中 NN 为 series 前缀，R 为固定字，M 为行号
  - **02 系列不标前缀**，直接写行号（如 `122`）
  - **其他 series 显式标注**（如 `04R003`）
- **field ID**：xlsx 列编号（如 A1、B0、J2a）

### 字段 md 底部行号 metadata（强制）

每个字段 md 文件**末尾**必须有一行 metadata：

```markdown
> src: {NN}R{M}
```

- `{NN}` = series 前缀（`02` / `03` / `04`）；**02 系列可省略 NN，仅写 `R{M}`**
- `R` = 固定字，代表 Row
- `{M}` = 该字段在该 series xlsx 中的行号（含 header 行）

例：`> src: 02R003` 表示此字段数据来自 02 xlsx 第 3 行；J 系列例：`> src: 04R003`。

**禁止**：顶部 `> row N` 格式（已统一迁移到底部）。

---

## 目录结构

每个 series 一行简介——读目录树就能知道该 series 干什么、是否本项目维护者必读。

```
docs/data-spec/
├── 01-card-view-spec/                    # 卡片视图设计规范——国际学生 3 秒掌握院校关键信息（5 大问题）
│   ├── 01_Card View Spec.xlsx
│   ├── README.md
│   └── card-view-spec.md                 # 总文件
│
├── 02-prompt-master-(fixed)/             # 109 字段 LLM 提示词母版——1,554 所院校结构化数据抽取的总规范（核心 SSOT）
│   ├── 02_Prompt Master (FIXED).xlsx
│   ├── prompt-master-(fixed).md          # 总文件
│   ├── field-index.md                    # 109 字段全局索引——给字段 ID 即可查中英文名/Source/序号
│   ├── field-001-a1.md ... field-109-n5.md   # 109 个字段文件（每字段一份提示词模板 + 验证规则）
│   └── issues/                           # 26 个 issue 单文件 + glossary.md
│
├── 03-china-llm-extraction/              # CN→EN 翻译流程增强——在 02 基础上新增 Route/Batch 两列，细化 11 个翻译类字段
│   ├── 03_China LLM Extraction.xlsx
│   ├── china-llm-extraction.md           # 总文件
│   ├── field-index.md                    # 11 个字段索引（A1/A5/A6/A8/A9/A11/A12/A13/B1/B4/B5）
│   └── field-001-a1-en-name.md ... field-015-b5-bachelors-upgrade-rate.md
│
├── 04-fees-extraction/                   # 留学生费用 9 字段——学费/住宿/生活费的 LLM 提取 + 系统计算混合策略
│   ├── 04_Fees Extraction.xlsx
│   ├── fees-extraction.md                # 总文件——核心产出 J7a（首年总费用）
│   ├── field-index.md                    # 9 个 J 系列字段索引
│   ├── field-090-j2a.md ... field-098-j9m.md
│   └── issues/                           # 10 个 issue 单文件 + glossary.md
│
├── 05-templates-(tier-3)/                # 通用模板——6 个对全部 1,554 所相同的字段，一次写入零 API 调用（省 9,324 次 LLM）
│   ├── 05_Templates (Tier 3).xlsx
│   ├── templates-(tier-3).md
│   └── issues/                           # 3 个 issue 单文件 + glossary.md
│
├── 06-program-taxonomy/                  # 专业名称标准化——19 大类 / 187 高频专业的统一中→英翻译表（影响 A9/C2/C4/C8/C9）
│   ├── 06_Program Taxonomy.xlsx
│   ├── program-taxonomy.md
│   └── issues/                           # 3 个 issue 单文件 + glossary.md
│
├── 07-enum-mappings/                     # 整数→英文/中文枚举映射表——LLM 返回整数，后端映射后存英文值（22 字段 × 129 行）
│   ├── 07_Enum Mappings.xlsx
│   ├── enum-mappings.md
│   └── issues/                           # 2 个 issue 单文件 + glossary.md
│
├── 08-cn-en-system-prompt/               # 中国 LLM (KIMI/Yuanbao) 提示词架构——CN 模型出中文 + Claude/GPT-4 出专业英文，避免 Chinglish
│   ├── 08_CN-EN System Prompt.xlsx
│   ├── cn-en-system-prompt.md
│   └── issues/                           # 1 个 issue 单文件 + glossary.md
│
├── 09-backend-fields/                    # 21 个非 LLM 字段清单——DATABASE / COMPUTED / SCRAPE / MANUAL 四类的权威分流
│   ├── 09_Backend Fields.xlsx
│   └── backend-fields.md
│
├── 10-batch-groups/                      # LLM 调用批处理分组——120 调用/院校 → 12 batches/院校，总调用量降 90%（数据团队侧）
│   ├── 10_Batch Groups.xlsx
│   └── batch-groups.md
│
├── 11-cross-validation/                  # 50 条字段间一致性规则——Flag / Auto-correct / 依赖型三类（IngestCollegeRequest 校验蓝本）
│   ├── 11_Cross-Validation.xlsx
│   └── cross-validation.md
│
├── 12-summary/                           # 107 字段类型分布与成本估算——抽取流水线的"宏观视图"（按 LLM/COMPUTED/SCRAPE/MANUAL/DATABASE/TEMPLATE 分布）
│   ├── 12_Summary.xlsx
│   └── summary.md
│
├── 13-system-prompt/                     # LLM 抽取系统提示词 + 失败重试梯度——数据团队工程实施指南
│   ├── 13_System Prompt.xlsx
│   └── system-prompt.md
│
├── 14-review-findings/                   # 12 个关键问题修复结果——v3.0 之前的设计决策溯源（理解"为什么字段是现在这样"）
│   ├── 14_Review Findings.xlsx
│   └── review-findings.md
│
├── summary-data-contract/                # 数据团队对接契约（自产）——POST /api/internal/colleges 端点的唯一权威契约（端点/鉴权/幂等/批量/字段）
│   └── summary-data-contract.md
│
├── summary-issues/                       # 维护者侧疑问汇总（自产）——按 series 分目录管理，每个 issue 独立文件
│   └── summary-issues.md                 # 索引入口
├── README.md                             # 根索引——给入口与定位
└── CLAUDE.md                             # 本规范——文件命名 + 目录组织
```

---

## 字段查询入口（重要）

**`02-prompt-master-(fixed)/field-index.md` 是全部 109 个字段的统一索引**——给字段 ID 即可定位中英文名、Source、序号。这是 data-spec 目录下**唯一**的字段查找入口，所有引用都应指向它。

### 查询路径

```
有字段 ID → 02-prompt-master-(fixed)/field-index.md 查中英文名、Source、序号
   ↓ 若需更多
   ├─ 字段详细提示词（02 系列） → 02-prompt-master-(fixed)/field-{seq}-{fid}.md
   ├─ 03 系列 Route/Batch/CN→EN → 03-china-llm-extraction/field-index.md
   ├─ 04 费用字段验证规则       → 04-fees-extraction/field-index.md
   └─ 枚举映射                   → 07-enum-mappings/enum-mappings.md
```

---

## 字段 md 归属原则（强制）

每个字段 md **只能**存在于该字段数据所在 xlsx 的目录。禁止在其他 dir 建 stub / pointer / duplicate 文件。

- 唯一权威 md 路径 = 字段所属 xlsx 的目录 + `field-{seq}-{fid}[-{topic}].md`

**Why**：避免"两份内容漂移"，破坏 SSOT 不变量。

### 跨 series 索引完整性 — 通过 field-index.md 外链承担

`02-prompt-master-(fixed)/field-index.md` 是"全局 109 字段索引"。当某字段的真实 md 不在 02 dir 而在其他 series 时，索引行的路径列允许使用**相对外链**指向另一目录的真实 md：

```markdown
| 090 | J2a | ... | [`../04-fees-extraction/field-090-j2a-degree-program-tuition.md`](../04-fees-extraction/field-090-j2a-degree-program-tuition.md) |
```

同理，子 series 的 `field-index.md`（如 `04-fees-extraction/field-index.md`）也可以反向外链回 02 dir（如 J6）。

### 跨 dir 字段归属真相表

| 字段 ID | 数据所在 xlsx | 唯一权威 md 路径 |
|--------|------------|--------------|
| J2a, J2b, J3, J7a, J7b, J8, J9, J9m | 04_Fees Extraction.xlsx | `04-fees-extraction/field-{seq}-{fid}-{topic}.md` |
| J6 | 02_Prompt Master (FIXED).xlsx (row 122) | `02-prompt-master-(fixed)/field-093-j6.md` |

---

## 新增 series Checklist

新增 xlsx 时：

```
mkdir {xx}-{topic}/                            # 创建目录（外层序号前缀仍保留）
将 {xx}_{Topic}.xlsx 直接放入 {xx}-{topic}/    # 与该 series 的 md 同处（保持 Excel 原始命名）
创建 {xx}-{topic}/{topic}.md                   # 总文件（无 xx- 前缀）
创建 {xx}-{topic}/field-index.md               # 字段索引（如有字段）
在 README.md 追加一行
```

---

## 源文件保护（红线）

- 🚫 **xlsx 源文件永远只读**——本目录所有 `*.xlsx` 是数据团队的权威源，**不修改、不删除、不改名、不移动**
- 解析 xlsx 只用只读工具（如 python `openpyxl.load_workbook(read_only=True)`），失败立即抛异常，不允许 fallback 到从 md 推断
- 即使是修复 xlsx 内的明显错误也不直接动 xlsx——记到对应 series 的 `issues.md`，由数据团队修订上游
- 📝 派生 md（主文件 / `field-*.md` / `sub-*.md` / `field-index.md`）可改，但**实质性内容修改前需先给修改理由 + 等用户确认**
- 🚫 **派生 md 禁止 xlsx 链接占位**——禁止出现 `> 详见源 xlsx：[...].xlsx` 这种"将读者甩回 xlsx"的写法。Prompt / Fallback / Validation / Example Response 等内容**必须 inline** 自 xlsx 解析后的实际值。设计目标：未来 xlsx 完全归档后，md 仍能独立存活

---

## Issues 文件格式

每个 series 的疑问汇总放在 `{series}/issues/` 目录（单 issue 单文件）。全局索引入口为 `issue-all.md`（含所有 series 共 45 个 issue 的总表）。

文件命名：`issue-sub-{N}.md`（N 从 1 起，与原 issue 顺序一致）。每个文件 = 一个 H1：

```markdown
# <问题一句话标题>

- **Stakeholders**: PM | RA | Dev | Data | Arch（可多选）
- **Severity**: 高 / 中 / 低
- **Location**: xlsx 行 X 列 Y / `field-seq-{fid}.md` / 关联 `<其他 md>`
- **Question**: <疑问句陈述，1-2 句>

**Details**

<必要的展开。若是矛盾，列双方原文 + 引用 path/line。>

**Why it matters**

<影响说明，1-3 条>

**Suggested direction**

<候选解法 1-3 条；可选>
```

**Index**: `docs/data-spec/issue-all.md` — 所有 series issue 的总表，支持按 series/severity/location 快速定位。

**Resolver**: `/issue-resolver` 命令 — 逐 issue 交互落地：用户给答案 → 写字段文件 → 移到 `bak/issue/{series}/`。

横切疑问（不属任何 xlsx，如多维排序 tie-break、hreflang 注入位置）放在 `summary-issues/issues-cross-cutting.md`。

### 登记前三步判断流程（避免破坏 SSOT）

派生 md 与 xlsx 的关系是"复述"，不是"修订"。在 issues 目录登记之前必须先判断错的归属：

1. 这条错**只在派生 md** 出现 → 派生 md 自身 typo → 一题一议提议修
2. 这条错 **xlsx 也有**，派生 md 复述了 xlsx 的错 → **不动 md**，登记 xlsx 上游待修
3. 这条错 **md 与 xlsx 不一致**（md 说 A，xlsx 说 B）→ 真正的派生 typo → 一题一议提议把 md 改回与 xlsx 一致

**反模式**：把"两边都错且一致"当 definite bug 改派生 md（破坏 SSOT，破坏 `compare_xlsx_to_md.py` 的可校验性）。

---

## compare_xlsx_to_md.py 工具价值（强制认知）

`docs/data-spec/scripts/compare_xlsx_to_md.py` 是 data-spec 目录的 **SSOT 校验工具**——将 xlsx 解析后的 JSON 与对应的 field-*.md 一对一比对，确保派生 md 忠实复述 xlsx。

**用途**：

- 每次 xlsx 上游修订后 → 跑 diff，确认 md 随 xlsx 同步
- 每次 field md 改动后 → 跑 diff，确认无引入 md/xlsx 漂移
- 发现 mismatch 时 → **先排除 footer 污染**（Notes `— > src:`），再定位真实差异

**注意**：mismatch 不一定是 md 错，也可能是 xlsx 上游错（见上方"登记前三步判断流程"）。上报前先判断归属。

**解析器跳过规则（强制）**：

xlsx 行同时满足以下全部条件时，解析器跳过该行，不计入字段数，不产生 field 文件：

1. `Field ID` 列为空
2. `EN Label` 列为空
3. `ZH Label` 列为空

即：**三列均为空的行直接忽略**，不做报错不缺文件处理。三列中任意一列有值则视为有效字段行，按正常流程解析。

**Why**：xlsx 中存在分节行（separator）和残留笔记行，它们的 `Field ID` 为空但 `EN/ZH Label` 也有值——这些行不触发跳过条件。真正的孤儿行（三列全空）是规划/迁移过程的副产品，不是有效字段定义，跳过处理可保持 119 → 101 的自然过滤逻辑，不引入额外复杂性。

**运行**：

```bash
python docs/data-spec/scripts/compare_xlsx_to_md.py \
  docs/data-spec/scripts/.tmp/02-prompt-master.json \
  "docs/data-spec/02-prompt-master-(fixed)/" \
  --out docs/data-spec/scripts/.tmp/02-diff.md
```

退出码 0 = 完全匹配，1 = 有 mismatch。

**当前校验基准值**：

- 02 dir（101 fields）：1 mismatch（B0 Prompt 列）→ 详见 `02-prompt-master-(fixed)/issues.md` §"B0 Prompt 列 xlsx 与 md 不一致"
- 04 dir（8 fields）：0 mismatch
- 文件名 + field-index 行号：全部一致（2026-04-27 verify_field_index.py 校验通过）

---

## 变更纪律

- **xlsx 文件名 / 文件本身**：保持 Excel 原始命名，永远只读（详见上方"源文件保护"）
- **目录名 vs 总文件名**：目录名 = `{xx}-{topic}/`，总文件名 = `{topic}.md`（去掉 xx- 前缀）
- **改 md → 必反查引用**：重命名前 grep 搜旧路径，定位所有引用点统一修复
- **新增字段 → 同步更新 02 dir field-index.md**：字段三位编号是全局序列，必须在 SSOT 维护
- **改派生源 md → 先提议等 y**：实质性内容修改前先给修改理由，等用户确认后再动手
