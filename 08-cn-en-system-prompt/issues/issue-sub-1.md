## Unverified data display strategy

- **Stakeholders**: PM | Arch | Data
- **Severity**: High
- **Location**: Dual-LLM consistency check / `summary-data-contract.md` §rejection rules / admin review queue
- **Question**: When dual-LLM extraction results disagree on a field → `verified=false`. Should this data be shown on frontend? Internal-only? Or rejected at ingest?

**Details**

Dual-LLM disagreement → `verified=false`. Three options:
1. Show on frontend (with disclaimer)
2. Internal-only (admin panel visible, not public)
3. Reject at ingest API

Impact: Ingest API accept/reject logic, ops review workflow, whether admin panel needs a "pending review" queue.

**Suggested direction**

Reject at ingest. Ingest API returns 422 for records with `verified=false`, error code `UNVERIFIED_DATA`.

Rationale: Cross-model consistency is the data team's responsibility (they should have their own human review workflow). This project does not maintain a "pending review" queue — keeps responsibility boundaries clean. Sync this decision to `summary-data-contract.md` §rejection rules.

> 1. dual-LLM：双大模型（两个 LLM 交叉校验）
> 2. disclaimer：免责声明
> 3. verified：已验证的
> 4. ingest：摄入/导入
> 5. pending review：待审核
> 6. ops：运维/运营
> 7. rationale：理由/依据
> 8. responsibility boundaries：职责边界
> 9. cross-model consistency：跨模型一致性
>
> 段落总结：双 LLM 交叉校验结果不一致 → `verified=false`。三种处理策略：1) 前端展示（带免责声明）；2) 仅内部可见（管理员面板可看）；3) 摄入时拒绝。推荐方案 3（摄入时拒绝 API 返回 422 + `UNVERIFIED_DATA` 错误码），由数据团队自行维护人工审核流程，项目侧不设"待审核"队列，职责边界清晰。

---

## 术语与缩写

| 术语 | 含义 |
|------|------|
| dual-LLM | 双大模型（两个 LLM 交叉校验） |
| disclaimer | 免责声明 |
| verified | 已验证的 |
| ingest | 摄入/导入 |
| pending review | 待审核 |
| ops | 运维/运营 |
| rationale | 理由/依据 |
| responsibility boundaries | 职责边界 |
| cross-model consistency | 跨模型一致性 |
