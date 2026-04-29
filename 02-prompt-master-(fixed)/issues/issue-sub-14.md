# E5/K10 Tier 1 MANUAL Fields Lack Entry Workflow and Admin UI

## Problem

E5 (Scholarships & Financial Aid) and K10 (Data Reference Year) are both marked Tier 1 MANUAL fields, meaning their values cannot be sourced via LLM extraction, database sync, or web scraping — they require human research and judgment. Neither field has a documented entry workflow, admin panel specification, or review process. Without a defined workflow, both fields will be empty when the data product launches.

Unknowns that remain open:
- Who is responsible for entering these values? (Data team? Institution relations? External consultant?)
- What interface is used for entry? (Filament `/admin`? Arco `/console`? A separate tool?)
- What is the review and approval flow before values go live?
- What is the correction workflow when an entered value is wrong?

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 39 | E5 | Scholarships & Financial Aid | 留学生奖学金 |
| 85 | K10 | Data Reference Year | 数据年份 |

**Option A — PM defines full entry workflow, build E5/K10 forms in admin panel**
PM defines the end-to-end workflow: who enters, who reviews, who approves, and on what cadence. Requirements for E5/K10 edit forms (form fields, validation rules, review state, audit trail, and correction workflow) are added to `docs/requirements/30-admin/`. Pros: complete solution, traceable accountability, professional data governance. Cons: requires PM decision and admin development before launch; highest upfront cost.

**Option B — Scope E5/K10 out of launch, demote to Tier 2**
Acknowledge that no human resource is available for manual entry at launch. Demote E5 and K10 to Tier 2, removing them from the launch deliverable. Pros: unblocks launch, no admin development needed now. Cons: Tier 1 gaps remain, student decision-making suffers (E5 scholarships missing), data freshness claim is weakened (K10 timestamp absent).

**Option C — Partial launch: build K10 form only, defer E5**
K10 (Data Reference Year) is a single integer — easy to enter and validate — and directly supports the data freshness claim. Prioritize building only the K10 edit form in the admin panel. E5 (Scholarships) is deferred to a post-launch iteration. Pros: addresses the more tractable field first, keeps data freshness verifiable at launch. Cons: E5 Tier 1 gap remains, scholarships data still missing for students.

## 问题（中文）

E5（留学生奖学金）和 K10（数据年份）均为 Tier 1 MANUAL 字段——它们既不能通过 LLM 抽取、数据库同步或爬虫获取，也无法通过系统计算得出，必须由人工研究判断后录入。两个字段均未定义录入工作流、管理后台规范和审核流程。若不解决，发布时这两个字段都将为空。

悬而未决的关键问题：
- 由谁负责录入？（数据团队？院校关系维护人员？外部顾问？）
- 通过什么界面录入？（Filament `/admin`？Arco `/console`？还是独立工具？）
- 数据上线前走什么审核和审批流程？
- 已录入数据出现错误时，通过什么流程纠错？

## 推荐方案（中文）

**方案 A — PM 定义完整录入工作流，在管理后台构建 E5/K10 编辑表单**
由 PM 定义端到端录入工作流：谁录入、谁审核、谁审批、周期如何。将 E5/K10 编辑表单的需求（表单字段、校验规则、审核状态、审计追踪、纠错流程）写入 `docs/requirements/30-admin/`。优点：完整解决方案，职责可追溯，专业数据治理；缺点：需 PM 决策且完成管理后台开发才能上线，前期成本最高。

**方案 B — 将 E5/K10 移出发布范围，降级为 Tier 2**
承认当前没有人力资源支持手动录入，将 E5 和 K10 降级为 Tier 2，不放入发布版本。优点：解除发布阻碍，无需立即开发管理后台；缺点：Tier 1 缺口依然存在，学生无法获得奖学金数据（影响择校决策），数据时效性标注也缺失。

**方案 C — 部分上线：仅构建 K10 编辑表单，E5 延后**
K10（数据年份）只是一个整数，录入和校验都很简单，且直接支撑数据时效性声明。优先在管理后台构建 K10 编辑表单，E5（奖学金）延后到发布后迭代。优点：先解决更易处理的字段，发布时数据时效性可验证；缺点：E5 的 Tier 1 缺口仍存在，奖学金数据仍然缺失。

---

## Glossary

> **entry workflow**: 录入工作流（数据从录入、审核到上线的完整流程定义）
> **admin panel**: 管理后台（供内部人员录入和管理数据的 Web 界面）
> **data freshness**: 数据时效性（数据最新程度的衡量，用户据此判断数据是否仍具参考价值）
> **audit trail**: 审计追踪（记录谁在何时对数据做了何种修改，便于事后追溯）
> **cadence**: 周期（录入/更新数据的固定频率，如每月更新一次）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| entry workflow | 录入工作流 | entry workflow |
| admin panel | 管理后台 | admin panel |
| data freshness | 数据时效性 | data freshness |
| audit trail | 审计追踪 | audit trail |
| cadence | 周期 | cadence |
| MANUAL | 人工录入字段（无法通过 LLM/爬虫/系统计算获取，必须人工录入的字段类型） | MANUAL |
| Tier 1 | 一级字段（最高优先级，必须在发布前完成） | Tier 1 |
| Tier 2 | 二级字段（重要但非发布门槛） | Tier 2 |
