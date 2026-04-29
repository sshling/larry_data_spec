# todo1 — field md 文件修复计划（已锁决议，待 y 执行）

> 本文件是修改计划。**等用户回 `y` 后再执行**。

---

## 决议（已锁）

| 决议项 | 选择 |
|------|------|
| 跨 dir 字段 md 处理 | **物理删除**错位 stub，每个字段 md 只在对应 xlsx 所在 dir |
| 02 dir field-index.md 中 J2a-J9m 8 行 | **保留**索引行，路径列改为指向 04 dir 的外链 |
| 04 dir field-index.md 中 J6 行 | **保留**索引行，路径列改为指向 02 dir 的外链 |
| 顶部 `> row N` 标记 | **删除**，改到底部 |
| 底部 metadata 格式 | `> 02-Row3`（短格式，不带"来源："前缀） |
| stub 文件的 `## 相关文档` 段 | **整段删除**（坏链 + 重复） |

---

## 一、字段归属真相表

| 字段 ID | 数据所在 xlsx | xlsx 行 | 唯一权威 md 应在 |
|--------|------------|--------|--------------|
| J2a | 04_Fees Extraction.xlsx | 3 | `04-fees-extraction/field-090-j2a-degree-program-tuition.md` |
| J2b | 04_Fees Extraction.xlsx | 9 | `04-fees-extraction/field-091-j2b-language-program-tuition.md` |
| J3  | 04_Fees Extraction.xlsx | 4 | `04-fees-extraction/field-092-j3-accommodation-fee.md` |
| J6  | 02_Prompt Master (FIXED).xlsx | 122 | `02-prompt-master-(fixed)/field-093-j6.md` |
| J7a | 04_Fees Extraction.xlsx | 14 | `04-fees-extraction/field-094-j7a-year1-total-degree.md` |
| J7b | 04_Fees Extraction.xlsx | 15 | `04-fees-extraction/field-095-j7b-year1-total-language.md` |
| J8  | 04_Fees Extraction.xlsx | 6 | `04-fees-extraction/field-096-j8-payment-methods.md` |
| J9  | 04_Fees Extraction.xlsx | 5 | `04-fees-extraction/field-097-j9-average-meal-cost.md` |
| J9m | 04_Fees Extraction.xlsx | 13 | `04-fees-extraction/field-098-j9m-monthly-meal-cost.md` |

---

## 二、操作清单（按执行顺序）

### Step 1 — 删除 02 dir 8 个错位 J stub 文件

**改什么**：8 个 stub 文件物理删除（对应字段已在 04 dir 有完整版）

**怎么改**：

```
rm docs/data-spec/02-prompt-master-(fixed)/field-090-j2a.md
rm docs/data-spec/02-prompt-master-(fixed)/field-091-j2b.md
rm docs/data-spec/02-prompt-master-(fixed)/field-092-j3.md
rm docs/data-spec/02-prompt-master-(fixed)/field-094-j7a.md
rm docs/data-spec/02-prompt-master-(fixed)/field-095-j7b.md
rm docs/data-spec/02-prompt-master-(fixed)/field-096-j8.md
rm docs/data-spec/02-prompt-master-(fixed)/field-097-j9.md
rm docs/data-spec/02-prompt-master-(fixed)/field-098-j9m.md
```

注：`field-093-j6.md` **不删**（J6 数据在 02 xlsx，这是它的正确归属）。

---

### Step 2 — 删除 04 dir 1 个错位 J6 stub 文件

**改什么**：1 个 stub 文件物理删除（J6 已在 02 dir 有完整版）

**怎么改**：

```
rm docs/data-spec/04-fees-extraction/field-093-j6-regional-cost-level.md
```

---

### Step 3 — 改 02 dir field-index.md 的 J2a-J9m 8 行（外链化）

**改什么**：把"路径"列改为指向 04 dir 真实文件的外链

**怎么改**：

需先 Read 当前 `02-prompt-master-(fixed)/field-index.md` 看实际表格列结构再用 Edit 改。预期改动 8 行：

```diff
- | 090 | J2a | Degree Program Tuition | 学历教育学费 | 1 | LLM | [field-090-j2a.md](./field-090-j2a.md) |
+ | 090 | J2a | Degree Program Tuition | 学历教育学费 | 1 | LLM | [`04-fees-extraction/field-090-j2a-degree-program-tuition.md`](../04-fees-extraction/field-090-j2a-degree-program-tuition.md) |
```

8 行（J2a/J2b/J3/J7a/J7b/J8/J9/J9m）同样套路。J6 一行（093）保持不变（仍指向本 dir）。

---

### Step 4 — 改 04 dir field-index.md 的 J6 行（外链化）

**改什么**：J6 那行的"路径"列改为指向 02 dir

**怎么改**：

```diff
- | 093 | J6 | Regional Cost Level | 区域费用水平 | 1 | LLM | [field-093-j6-regional-cost-level.md](./field-093-j6-regional-cost-level.md) |
+ | 093 | J6 | Regional Cost Level | 区域费用水平 | 1 | LLM | [`02-prompt-master-(fixed)/field-093-j6.md`](../02-prompt-master-(fixed)/field-093-j6.md) |
```

只改 J6 一行；其他 8 行（J2a-J9m）保持不变（仍指向本 dir）。

---

### Step 5 — 写一次性 Python 脚本：顶部 row 标记 → 底部短格式

**改什么**：写 `docs/data-spec/scripts/migrate_row_marker.py`

**怎么改**：

脚本逻辑：

```python
# 输入: dir 路径 + dir-prefix（如 "02"）
# 对 dir 下所有 field-*.md 文件：
#   1. 找到顶部第一处 "> row N" 行（一般在第 3 行）
#   2. 提取 N
#   3. 删除该行（含前后空行整理）
#   4. 在文件末尾追加：
#        \n---\n\n> {prefix}-Row{N}\n
# 失败立即抛异常，不静默跳过
```

**不**直接执行 Step 6，先 Read 1-2 个产物文件人工核对脚本行为正确。

---

### Step 6 — 跑脚本批量处理 119 个文件

**改什么**：

| 目录 | 待处理文件数 |
|----|-----------|
| `02-prompt-master-(fixed)/` | 100（已删 8 个 J stub 后剩余字段 md） |
| `03-china-llm-extraction/` | 11 |
| `04-fees-extraction/` | 8（已删 J6 stub 后剩余 J 系列） |
| **合计** | **119** |

**怎么改**：

```bash
python docs/data-spec/scripts/migrate_row_marker.py \
  "docs/data-spec/02-prompt-master-(fixed)" 02

python docs/data-spec/scripts/migrate_row_marker.py \
  docs/data-spec/03-china-llm-extraction 03

python docs/data-spec/scripts/migrate_row_marker.py \
  docs/data-spec/04-fees-extraction 04
```

每跑一次 dir 报告"处理 X 文件，跳过 Y 文件（无 row 标记）"。

---

### Step 7 — 跑 `compare_xlsx_to_md.py` 双重验证

**改什么**：不改文件，只验证

**怎么改**：

```bash
# 02 dir：预期 1 mismatch（B0 已知上游 typo，与本次改动无关）
python docs/data-spec/scripts/compare_xlsx_to_md.py \
  docs/data-spec/scripts/.tmp/02-prompt-master.json \
  "docs/data-spec/02-prompt-master-(fixed)/" \
  --out docs/data-spec/scripts/.tmp/02-diff-after.md

# 04 dir：预期 0 mismatch
python docs/data-spec/scripts/compare_xlsx_to_md.py \
  docs/data-spec/scripts/.tmp/04-fees-extraction.json \
  docs/data-spec/04-fees-extraction/ \
  --out docs/data-spec/scripts/.tmp/04-diff-after.md
```

如出现非预期 mismatch 立即停止报告。

---

### Step 8 — 验证 xlsx mtime / size 不变（红线复核）

**改什么**：不改文件，红线检查

**怎么改**：

```bash
stat "docs/data-spec/02-prompt-master-(fixed)/02_Prompt Master (FIXED).xlsx"
stat "docs/data-spec/04-fees-extraction/04_Fees Extraction.xlsx"
```

mtime/size 必须与 todo1.md 写入前的快照一致：

- 02 xlsx 期望：`2026-04-18 19:49:44.156489900 +0800 / 26363`
- 04 xlsx 期望：`2026-04-18 19:49:45.012654600 +0800 / 9096`

---

## 三、最终预期产物

| 路径 | 状态 |
|----|----|
| 02 dir 8 个 J stub | 删除 |
| 02 dir field-093-j6.md | 保留，row 标记移底部 → `> 02-Row122` |
| 02 dir 其他 100 个字段 md | 保留，row 标记移底部 → `> 02-Row{N}` |
| 02 dir field-index.md | J2a-J9m 8 行外链化指向 04 dir |
| 03 dir 11 个字段 md | 保留，row 标记移底部 → `> 03-Row{N}` |
| 04 dir J6 stub | 删除 |
| 04 dir 8 个 J 系列字段 md（J2a-J9m） | 保留，row 标记移底部 → `> 04-Row{N}` |
| 04 dir field-index.md | J6 行外链化指向 02 dir |
| `scripts/migrate_row_marker.py` | 新增 |
| 所有 xlsx | 不动 |

---

## 四、不做的事

- 不动任何 xlsx
- 不改 issues.md 内容（其中"详见源 xlsx"如果是引用问题描述，保持原样）
- 不改 prompt-master-(fixed).md / fees-extraction.md / china-llm-extraction.md / sub-*.md
- 不为 02 dir 删除的 8 个 J 创建 redirect 文件、不留 placeholder

> 注：`docs/data-spec/CLAUDE.md` 会被修改——见下方"附加变更"小节。

---

## 五、风险与回滚

---

## 六、附加变更：`docs/data-spec/CLAUDE.md` 强化（5 条新规则）

在执行 Step 1-8 同时，对 `docs/data-spec/CLAUDE.md` 增加 5 条强制约束规则，避免今后误操作。

### Step 9 — 在"## 命名规则总表"小节末尾追加"底部行号 metadata"段（候选 3）

**改什么**：在现有 "### 字段文件三位编号" 段之后，追加新段。

**怎么改**（追加内容）：

```markdown
### 字段 md 底部行号 metadata（强制）

每个字段 md 文件**末尾**必须有一行 metadata：

\`\`\`markdown
> {NN}-Row{M}
\`\`\`

- `{NN}` = series 目录前缀（`02` / `03` / `04`）
- `{M}` = 该字段在该 series xlsx 中的行号（含 header）

例：`> 02-Row3` 表示数据来自 02 xlsx 第 3 行。

**禁止**：顶部 `> row N` 旧格式（已统一迁移到底部）。

**自动化检测**：`grep -L "^> 0[2-9]-Row[0-9]\+$" field-*.md` 应无输出。
```

---

### Step 10 — 在"## 字段查询入口"之后新增"## 字段 md 归属原则"小节（候选 1 + 候选 5）

**改什么**：新加一节，位置在 "## 字段查询入口（重要）" 与 "## 新增 series Checklist" 之间。

**怎么改**（新增内容）：

```markdown
## 字段 md 归属原则（强制）

每个字段 md **只能**存在于该字段数据所在 xlsx 的目录。

- 禁止在其他 dir 建 stub / pointer / duplicate 文件
- 唯一权威 md 路径 = 字段所属 xlsx 的目录 + `field-{NNN}-{fid}[-{topic}].md`

**Why**：避免"两份内容漂移"，破坏 SSOT 不变量。

### 跨 series 索引完整性 — 通过 field-index.md 外链承担

`02-prompt-master-(fixed)/field-index.md` 是"全局 109 字段索引"。当某字段的真实 md 不在 02 dir 而在其他 series 时，索引行的"路径"列允许使用**相对外链**指向另一目录的真实 md：

\`\`\`markdown
| 090 | J2a | ... | [`04-fees-extraction/field-090-j2a-degree-program-tuition.md`](../04-fees-extraction/field-090-j2a-degree-program-tuition.md) |
\`\`\`

同理，子 series 的 `field-index.md`（如 `04-fees-extraction/field-index.md`）也可以反向外链回 02 dir（如 J6）。

### 跨 dir 字段归属真相表（截至 v1）

| 字段 ID | 数据所在 xlsx | 唯一权威 md 路径 |
|--------|------------|--------------|
| J2a, J2b, J3, J7a, J7b, J8, J9, J9m | 04 xlsx | `04-fees-extraction/field-{NNN}-{fid}-{topic}.md` |
| J6 | 02 xlsx (row 122) | `02-prompt-master-(fixed)/field-093-j6.md` |
```

---

### Step 11 — 在"## 源文件保护（红线）"小节末尾追加"禁止 xlsx 链接占位"段（候选 2）

**改什么**：在现有 4 条 bullet 后追加。

**怎么改**（追加内容）：

```markdown
- 🚫 **派生 md 禁止 xlsx 链接占位**——禁止出现 `> 详见源 xlsx：[...].xlsx` 这种"将读者甩回 xlsx"的写法。Prompt / Fallback / Validation / Example Response 等内容**必须 inline** 自 xlsx 解析后的实际值
- 自动化检测：`grep -rn "详见源 xlsx" docs/data-spec/*/field-*.md` 应无命中
- 设计目标：未来 xlsx 完全归档后，md 仍能独立存活（"今后将完全丢去 xlsx，只保留 md"）
```

---

### Step 12 — 在"## Issues 文件格式"小节末尾追加"登记前三步判断流程"段（候选 4）

**改什么**：在现有横切疑问段之后追加新段。

**怎么改**（追加内容）：

```markdown
### 登记前三步判断流程（避免破坏 SSOT）

派生 md 与 xlsx 的关系是"复述"，不是"修订"。在 issues.md 登记之前必须先判断错的归属：

1. 这条错**只在派生 md** 出现 → 派生 md 自身 typo → 一题一议提议修
2. 这条错 **xlsx 也有**，派生 md 复述了 xlsx 的错 → **不动 md**，登记 xlsx 上游待修
3. 这条错 **md 与 xlsx 不一致**（md 说 A，xlsx 说 B）→ 真正的派生 typo → 一题一议提议把 md 改回与 xlsx 一致

**反模式**：把"两边都错且一致"当 definite bug 改派生 md（破坏 SSOT，破坏 `compare_xlsx_to_md.py` 的可校验性）。

详见 memory `feedback_xlsx_read_only.md` "关键派生纪律"段。
```

---

### Step 13 — 验证 `docs/data-spec/CLAUDE.md` 改动

**怎么改**：

```bash
wc -l docs/data-spec/CLAUDE.md           # 期望增长约 50 行
grep -c "^## " docs/data-spec/CLAUDE.md  # 期望从 7 个 H2 增长到 8 个
grep -c "^### " docs/data-spec/CLAUDE.md # 期望增长 3 个
```

---

## 七、最终预期产物补充

| 路径 | 状态 |
|----|----|
| `docs/data-spec/CLAUDE.md` | 新增 4 个段落（候选 1+2+3+4，候选 5 合到候选 1 的"跨 series 索引完整性"子段） |

---

## 八、待 y 执行

回复 `y` = 立即执行 Step 1 → Step 13（含 CLAUDE.md 强化）。

回复其他内容 = 视为补充信息，重新调整方案。
