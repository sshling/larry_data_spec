# Currency and Exchange Rate

## Problem

J5 (insurance) is referenced in the J7a/J7b formulas (Year 1 Total = J2a + J3 + J5 + J9m × 10), but J5 does not appear in the 04-fees-extraction field-index — is it a COMPUTED field or a static constant? Additionally, the system handles multi-currency data (THB/IDR/PKR) sourced from data teams. Three architectural questions arise:

1. **Exchange rate updates**: Should rates be fetched automatically (e.g., daily cron pulling from ECB API) or updated manually? Where are rates stored, and does an update trigger ISR revalidation for affected college pages?
2. **J5 insurance**: Is it a computed value or a static constant? If static, where is it configured (e.g., `config/fees.php`) and what is the annual review cycle?
3. **Multi-currency conversion**: Should the frontend auto-convert original currencies (THB/IDR/PKR) to RMB, or should the backend pre-compute and store RMB values?

## Recommended Solutions

**Option A — Backend pre-compute with daily ECB sync**
Daily cron `php artisan rates:update` pulls public rates (e.g., ECB API) into an `exchange_rates` table. On each college data ingestion, the backend converts THB/IDR/PKR amounts to RMB using the latest stored rate and stores the RMB value. ISR revalidation is triggered via `revalidatePath('/colleges/[slug]')` for affected pages. J5 insurance is a static constant in `config/fees.php` (reviewed annually in January).

> Multi-currency switcher is out of scope for V1; display only original currency + RMB side by side.

Pros: consistent RMB values stored, no runtime conversion overhead, ISR triggered on rate update. Cons: requires new `exchange_rates` table and cron job.

**Option B — Frontend runtime conversion with manual rate admin**
Exchange rates are updated manually via an admin panel (no automatic fetch). The frontend reads the latest rate from an API endpoint and performs client-side conversion. ISR revalidation is not triggered by rate changes. J5 insurance remains a static constant.

Pros: simpler backend, no new table. Cons: rate accuracy depends on manual updates; client-side conversion adds runtime latency; no ISR invalidation on rate change.

**Option C — Hybrid: ECB sync + backend pre-compute for Tier-1 fields, frontend display only for Tier-2**
Same daily ECB sync as Option A. Tier-1 cost fields (J2a, J2b, J3) are pre-converted to RMB at ingest time. Tier-2 fields (J9, J9m) are displayed in original currency with RMB reference only. J5 is static constant.

Pros: balances accuracy and implementation effort. Cons: mixed display may confuse users; still requires `exchange_rates` table and cron.

## 问题（中文）

J5（保险费）出现在 J7a/J7b 的计算公式中（首年总费用 = J2a + J3 + J5 + J9m × 10），但 J5 不在 04-fees-extraction 的 field-index 中——它是计算字段还是静态常量？此外，系统需要处理来自数据团队的多币种数据（THB/IDR/PKR）。三个架构问题：

1. **汇率更新**：汇率应自动获取（如每日 cron 从 ECB API 拉取）还是手动更新？汇率存在哪里？更新时是否触发受影响院校页面的 ISR 重新生成？
2. **J5 保险费**：它是计算值还是静态常量？如果是常量，配置在哪里（如 `config/fees.php`），年度审核周期是什么？
3. **多币种转换**：前端应自动将原始币种（THB/IDR/PKR）转换为人民币，还是后端预计算并存储人民币值？

## 推荐方案（中文）

**方案 A — 后端预计算 + 每日 ECB 同步**
每日 cron `php artisan rates:update` 从公开 API（如欧洲央行 API）获取汇率，存入 `exchange_rates` 表。每次院校数据摄入时，后端使用最新存储的汇率将 THB/IDR/PKR 金额转换为人民币并存储。通过 `revalidatePath('/colleges/[slug]')` 触发受影响页面的 ISR 重新生成。J5 保险费作为静态常量写在 `config/fees.php` 中（每年一月审核一次）。

> V1 暂不提供多币种切换器，仅展示原始币种与人民币并列显示。

优点：人民币值存储一致，无运行时转换开销，汇率更新时触发 ISR。缺点：需要新增 `exchange_rates` 表和 cron 任务。

**方案 B — 前端运行时转换 + 手动管理汇率**
汇率通过管理后台手动更新（不自动获取）。前端从 API 端点读取最新汇率并在客户端执行转换。汇率变化不触发 ISR 重新生成。J5 保持静态常量。

优点：后端更简单，无需新表。缺点：汇率准确性依赖手动更新；客户端转换增加运行时延迟；汇率变化不触发 ISR。

**方案 C — 混合方案：ECB 同步 + 后端预计算 Tier-1 字段，前端仅展示 Tier-2**
与方案 A 相同的每日 ECB 同步。Tier-1 费用字段（J2a、J2b、J3）在摄入时预转换为人民币。Tier-2 字段（J9、J9m）仅展示原始币种并附带人民币参考。J5 为静态常量。

优点：平衡准确性与实现成本。缺点：混合展示可能让用户困惑；仍需 `exchange_rates` 表和 cron。

---

## Glossary

> **invalidation**: 使缓存数据失效的操作——在 Next.js ISR 中清除旧页面缓存，以便下次请求触发全新渲染
> **ISR**: Incremental Static Regeneration（增量静态再生）—— Next.js 的按需缓存失效与页面重建机制
> **cron**: 定时任务——按固定时间表自动执行的程序；此处指每日的 `rates:update` 任务
> **ECB**: European Central Bank（欧洲中央银行）—— 通过公开 API 提供权威每日汇率参考值
> **pre-compute**: 预计算——在数据摄入时提前计算并存储结果，而非每次请求时实时计算

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| invalidation | 失效、缓存失效（Next.js ISR 机制中清除旧页面缓存的操作） | the act of making cached data stale |
| ISR | 增量静态再生（Next.js 按需缓存失效与页面重建机制） | Incremental Static Regeneration |
| cron | 定时任务（按固定时间表自动执行的程序） | scheduled task |
| ECB | 欧洲中央银行（其 API 提供权威汇率参考值） | European Central Bank |
| pre-compute | 预计算（在数据摄入时提前计算并存储，而非每次请求时实时计算） | calculate and store in advance |
| THB | 泰铢 | Thai Baht |
| IDR | 印尼盾 | Indonesian Rupiah |
| PKR | 巴基斯坦卢比 | Pakistani Rupee |
| RMB | 人民币 | Renminbi |
