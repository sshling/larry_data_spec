# 02 Field MDs Missing Cross-Links to 03 Series Enhancement Layer

## Problem

The 03 series (`03-china-llm-extraction/`) applies a CN-to-EN translation-layer enhancement to 11 LLM fields originally defined in 02 series. However, each of those 11 field mds in `02-prompt-master-(fixed)/` contains no pointer to the corresponding `03-china-llm-extraction/` file. A maintainer editing a 02 field md sees only the 02 Prompt — they cannot know that a 03 translation layer is applied on top.

This creates three concrete risks:

1. **Silent drift** — editing the 02 Prompt without checking 03 could inadvertently break the CN→EN enhancement layer, and the drift would go unnoticed until a data audit.
2. **Undefined execution order** — it is not documented whether 03 runs before or after 02 extraction, meaning the enhancement could be applied at the wrong stage.
3. **Untrackable fields** — without cross-links, there is no way to audit which fields have passed through CN→EN enhancement without reading both series manually.

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 1 | A1 | College Name (English) | 英文校名 |
| 4 | A5 | Institution Level | 办学层次 |
| 5 | A6 | Public / Private | 办学性质 |
| 6 | A8 | Year Established | 创办时间 |
| 7 | A9 | Subject Specialization | 院校类别 |
| 9 | A11 | Official Website | 官方网站 |
| 10 | A12 | International Office Website | 国际处网站 |
| 11 | A13 | About | 院校简介 |
| 13 | B1 | National "Double High" Status | 双高计划 |
| 14 | B4 | Provincial Recognition | 省级示范/骨干 |
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 |

## Recommended Solutions

**Option A — Add "See also" annotations to all 11 affected 02 field mds, and document execution order in `13-system-prompt.md`**

In each of the 11 affected `02-prompt-master-(fixed)/field-{seq}-{fid}.md` files, add a line such as:

```markdown
> See also: ../03-china-llm-extraction/field-{NNN}-{fid}.md
```

Then in `13-system-prompt.md`, document the execution order as: "02 extraction first, then 03 CN→EN enhancement second."

Pros: Low effort, non-breaking, enables auditability immediately. Cons: Still no structural enforcement — a future editor could ignore the annotation.

**Option B — Treat 03 as the authoritative superset; migrate 02 prompts for the 11 fields into 03 and add back-references**

Move the 02 Prompt content for the 11 fields into the corresponding `03-china-llm-extraction/field-*.md` files as the base layer. Add a pointer in each 02 field md: `> This field is enhanced by 03-china-llm-extraction/; see that file for the authoritative Prompt.` Keep the 02 files as stubs.

Pros: One authoritative location per field, eliminates dual-Prompt confusion. Cons: Requires data team coordination to confirm 03 supersedes 02 entirely; more migration work than Option A.

**Option C — Add structural enforcement in the extraction pipeline (Route/Batch columns)**

Extend the field-index.md format to include a new `Enhancement` column that explicitly records which series enhances which field (e.g., "03"). Update `compare_xlsx_to_md.py` to validate that 03-enhanced fields have corresponding 03 md files present.

Pros: Machine-checkable, future-proof against drift. Cons: Requires changes to the parsing/validation tooling; higher upfront cost.

## 问题（中文）

03 系列（`03-china-llm-extraction/`）对来自 02 系列的 11 个 LLM 字段添加了中译英翻译层增强。然而，这 11 个字段在 `02-prompt-master-(fixed)/` 下的 md 文件中，没有任何指向对应 `03-china-llm-extraction/` 文件的链接。维护者打开一个 02 字段 md，只会看到 02 的 Prompt 内容，根本无从得知 03 在其上还有一层翻译增强。

这产生了三个具体风险：

1. **静默漂移** — 在不知道 03 存在的情况下修改 02 Prompt，可能在不知不觉中破坏 03 的翻译层，差异直到数据审计时才会被发现。
2. **执行顺序未定义** — 文档中没有记录 03 是在 02 提取之前、之后还是同时执行，增强可能在错误的阶段被应用，产生不可预测结果。
3. **字段无法追踪** — 没有跨链接，维护者无法通过阅读 02 目录确认哪些字段已经经过中译英增强，必须手动查阅两个系列的全部文件。

涉及字段：A1、A5、A6、A8、A9、A11、A12、A13、B1、B4、B5（共 11 个）。

## 推荐方案（中文）

**方案 A — 在 11 个受影响的 02 字段文件中添加"另见"注解，并在 `13-system-prompt.md` 中记录执行顺序**

在每一个受影响的 `02-prompt-master-(fixed)/field-{序号}-{字段ID}.md` 文件中加入一行：

```markdown
> See also: ../03-china-llm-extraction/field-{NNN}-{fid}.md
```

并在 `13-system-prompt.md` 中记录执行顺序："先执行 02 提取，再执行 03 中译英增强"。

优点：操作成本低、非破坏性、立即可审计。缺点：缺乏结构性约束，未来编辑者可能忽略注解。

**方案 B — 将 03 定为权威超集；将 11 个字段的 02 Prompt 内容迁移到 03，02 文件改为存根**

将 02 系列中这 11 个字段的 Prompt 内容迁移到对应的 `03-china-llm-extraction/field-*.md` 文件作为基础层；在每个 02 字段 md 中保留指针：`> 此字段由 03-china-llm-extraction/ 增强；权威 Prompt 见该文件。`02 文件保留但退化为存根。

优点：每个字段只有一处权威来源，消除双 Prompt 混淆。缺点：需要数据团队确认 03 完全替代 02；迁移工作量大于方案 A。

**方案 C — 在提取流水线中加入结构性强制（Route/Batch 列）**

扩展 field-index.md 格式，新增 `Enhancement` 列，显式记录哪个系列增强了哪个字段（如"03"）。更新 `compare_xlsx_to_md.py`，验证 03 增强的字段是否同时存在对应的 03 md 文件。

优点：机器可校验、面向未来、防漂移。缺点：需要修改解析/验证工具链；前期成本最高。

---

## Glossary

> **silent drift**: 静默漂移（两个相关文件逐渐失去同步而不被注意）
> **execution order**: 执行顺序（多个处理阶段的相对顺序）
> **annotation-only change**: 仅注解变更（仅添加引用链接，不改变实质内容）
> **unpredictable results**: 不可预测结果
> **audit**: 审计（检查或验证）
> **batched**: 批量处理（一次操作处理多个对象）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
| --- | --- | --- |
| silent drift | 静默漂移（两个相关文件逐渐失去同步而不被注意） | silent drift |
| execution order | 执行顺序（多个处理阶段的相对顺序） | execution order |
| annotation-only change | 仅注解变更（仅添加引用链接，不改变实质内容） | annotation-only change |
| unpredictable results | 不可预测结果 | unpredictable results |
| audit | 审计（检查或验证） | audit |
| batched | 批量处理（一次操作处理多个对象） | batched |
| CN→EN | 中译英 | Chinese-to-English translation |
| translation layer | 翻译层（初采后进行中译英的处理层） | translation layer |