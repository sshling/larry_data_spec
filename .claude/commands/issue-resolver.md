# /issue-resolver — 逐 issue 答疑落地

按顺序处理 data-spec 各 series 的 issue 文件：用户确认方案 → 答案写入字段文件 → issue 移到 bak → 联动关闭相关 issue。

索引入口：`docs/data-spec/issue-all.md`（所有 series 的 issue 总表）

---

## 执行流程

### Step 1 — 选择 series

查阅 `issue-all.md` 了解各 series 待处理 issue 总数。从 `02-prompt-master-(fixed)/issues/1.md` 开始，逐 series 处理。

### Step 2 — 读当前 issue 内容

读取 `issues/issue-sub-{N}.md`，展示：
- 标题（H1）
- Stakeholders / Severity / Location
- Question
- Details（表格/字段列表）
- Why it matters
- Suggested direction

### Step 3 — 用户给出答案

等待用户陈述解决方案（字段值/约束/定义/公式/决策）。

### Step 4 — 确定受影响的字段文件

根据 issue `Location` 或 `Details` 中出现的字段 ID，查 `field-index.md` 确认：
- seq 编号
- 字段文件路径

### Step 5 — 写字段文件

在对应 `field-{seq}-{fid}.md` 末尾追加：

```markdown
---

## Solution

> **Resolved via**: `issues/issue-sub-{N}.md`

<用户答案正文>
```

### Step 6 — 关闭 issue

1. 创建 `bak/issue/{series}/issue-sub-{N}.md`（如父目录不存在则一并创建）
2. 将原 `issues/issue-sub-{N}.md` 内容写入 bak（包含末尾的 `> src:` 行号 metadata）
3. 删除原 `issues/issue-sub-{N}.md`

### Step 7 — 联动关闭扫描

关闭当前 issue 后，grep 扫描同 series 其他 open issues（`issues/*.md`），如果其他 issue 的 `Question` / `Details` 也被本答案直接回答，则：

1. 通知用户："发现联动关闭：issues/issue-sub-{M}.md 也被此答案解决，是否一并关闭？"
2. 用户确认后，重复 Step 5–6 处理该 issue

### Step 8 — 下一个

重复 Step 2–7，直到用户说"结束"。

---

## bak 目录结构

```
bak/issue/
├── 02-prompt-master-(fixed)/
│   ├── issue-sub-1.md
│   ├── issue-sub-2.md
│   └── glossary.md
├── 04-fees-extraction/
│   └── issue-sub-1.md
└── ...
```

---

## 字段文件 Solution 追加格式

```markdown
---

## Solution

> **Resolved via**: `../issues/1.md`

<答案正文>
```

**注意**：路径使用相对路径（从字段文件到 issues 目录）。

---

## 联动关闭判断

满足以下任一条件的其他 open issue 应建议联动关闭：

1. **同一字段**：其他 issue 询问的是本 issue 已解决的同一字段（如 B0）
2. **依赖解决**：本答案直接回答了其他 issue 的 Question（如"B0 公式确定后，B0 的 Tier=NULL 问题也随之解决"）
3. **重复疑问**：两个 issue 询问的是同一个根本问题，只是表述不同

---

## 交互约定

- 每个 issue 独立处理，用户给出答案后才写文件
- 不确定字段文件路径时，查 `field-index.md` 确认
- 用户可以一次确认多个联动 issue，一起关闭
- 用户说"跳过"则保留当前 issue，继续下一个
- 用户说"结束"则命令终止

---

## 初始状态

首次运行 `/issue-resolver`，从 `02-prompt-master-(fixed)/issues/1.md` 开始。
索引总表位于 `docs/data-spec/issue-all.md`。
