# data-spec Issues — All Series Index

> Use `/issue-resolver` to work through issues in order. Resolved issues are moved to `bak/issue/{series}/`.

---

## 02-prompt-master-(fixed) — 26 issues

| # | Severity | Title | File |
|---|---|---|---|
| 1 | High | B0 — Quality Rating Formula Undefined, Backend Cannot Implement | `issue-sub-1.md` |
| 2 | Medium | Hallucination Risk column — four encodings, zero consistency | `issue-sub-2.md` |
| 3 | High | 11 LLM fields — Hallucination Risk is NULL, retry strategy undefined | `issue-sub-3.md` |
| 4 | High | 13 LLM fields — primary Prompt fails, no fallback text defined | `issue-sub-4.md` |
| 5 | High | 19 fields — Validation Rule is NULL, no format gate at ingest | `issue-sub-5.md` |
| 6 | High | 15 LLM fields — Batch Group is NULL, extraction slot undefined | `issue-sub-6.md` |
| 7 | Medium | J6 — the only J-Fees field stranded in 02 xlsx | `issue-sub-7.md` |
| 8 | Medium | C15 — misplaced 80 rows below its C-Programs section header | `issue-sub-8.md` |
| 9 | Medium | Field ID numbering gaps (B2/B3, A3/A7, C3/C13 missing) | `issue-sub-9.md` |
| 10 | High | C2 — Tier=NULL foundation field, three Tier 1 dependents blind to it | `issue-sub-10.md` |
| 11 | Medium | E2 — weak vs strong constraint, xlsx vs 11 series wording mismatch | `issue-sub-11.md` |
| 12 | Medium | D2 — Tier=NULL but C6 cross-validation rule references it | `issue-sub-12.md` |
| 13 | High | 14 COMPUTED fields — formulas scattered, 09-backend-fields coverage unknown | `issue-sub-13.md` |
| 14 | Low | 9 TEMPLATE fields — series title says "Tier 3" but fields span all 3 tiers | `issue-sub-14.md` |
| 15 | High | 3 SCRAPE fields — no scraping spec (domain whitelist, deduplication, platform list) | `issue-sub-15.md` |
| 16 | High | E5/K10 MANUAL Tier 1 fields — no entry workflow, no admin UI, no review process | `issue-sub-16.md` |
| 17 | Medium | A2/A4/G1 — DATABASE fields, moe:sync unimplemented, ingest behavior undefined | `issue-sub-17.md` |
| 18 | Medium | F2 — Ambiguous Date-or-text Format, No ISO 8601 Enforcement | `issue-sub-18.md` |
| 19 | Low | 50 vs 42 cross-validation rules — unexplained 8-rule gap, no field-level back-references | `issue-sub-19.md` |
| 20 | Medium | N2 Data Sources — COMPUTED field with no formula defined | `issue-sub-20.md` |
| 21 | Medium | I8/K11/M6 — 3 COMPUTED Tier=NULL fields with no formula defined anywhere | `issue-sub-21.md` |
| 22 | High | 11 Fields — 02 Field MDs have no cross-links to 03 series enhancements | `issue-sub-22.md` |
| 23 | High | [DONE] 02 Field MD vs XLSX Content Drift Check | `issue-sub-23.md` |
| 24 | Medium | B0 Prompt Column Mismatch — "B1-B4" vs "B1,B4,B5" | `issue-sub-24.md` |
| 25 | Medium | Hallucination Risk × Tier interaction — no decision matrix for scheduling | `issue-sub-25.md` |
| 26 | Medium | 7 Series Missing Exhaustive Analysis | `issue-sub-26.md` |

---

## 04-fees-extraction — 10 issues

| # | Severity | Title | File |
|---|---|---|---|
| 1 | High | Computation Timing and Format Parsing | `issue-sub-1.md` |
| 2 | High | Currency and Exchange Rate | `issue-sub-2.md` |
| 3 | High | 02 vs 04 xlsx Schema Mismatch | `issue-sub-3.md` |
| 4 | High | Fallback Strategy | `issue-sub-4.md` |
| 5 | Medium | 04 Route Column Conflates LLM Routing with Data Source Type | `issue-sub-5.md` |
| 6 | Medium | Hallucination Risk Encoding Inconsistency (Cross-Series) | `issue-sub-6.md` |
| 7 | Low | xlsx Row 24 Says "4 LLM Fields" but Lists 5 — Upstream Typo | `issue-sub-7.md` |
| 8 | High | J6 Orphan: xlsx Data in 02, Cross-Referenced from 04 field-index | `issue-sub-8.md` |
| 9 | Medium | Batch="F" Semantics Undefined | `issue-sub-9.md` |
| 10 | Medium | COMPUTED Fields Not Broken Down by Tier in Statistics | `issue-sub-10.md` |

---

## 05-templates-(tier-3) — 3 issues

| # | Severity | Title | File |
|---|---|---|---|
| 1 | Medium | Long Text Rendering Format | `issue-sub-1.md` |
| 2 | Medium | Multi-Language Extension | `issue-sub-2.md` |
| 3 | Low | Template Storage Strategy | `issue-sub-3.md` |

---

## 06-program-taxonomy — 3 issues

| # | Severity | Title | File |
|---|---|---|---|
| 1 | High | Multi-select field modeling | `issue-sub-1.md` |
| 2 | Medium | Programs table design | `issue-sub-2.md` |
| 3 | Medium | Data consistency (C2 → C4/C8/C9 linkage) | `issue-sub-3.md` |

---

## 07-enum-mappings — 2 issues

| # | Severity | Title | File |
|---|---|---|---|
| 1 | Medium | Enum storage approach | `issue-sub-1.md` |
| 2 | Medium | Search performance | `issue-sub-2.md` |

---

## 08-cn-en-system-prompt — 1 issue

| # | Severity | Title | File |
|---|---|---|---|
| 1 | Medium | Unverified data display strategy | `issue-sub-1.md` |

---

## 03 / 09–14 — No issues recorded

| Series | Status |
|--------|--------|
| 03-china-llm-extraction | `issues/README.md` — no issue files |
| 09-backend-fields | `issues/README.md` — no issue files |
| 10-batch-groups | `issues/README.md` — no issue files |
| 11-cross-validation | `issues/README.md` — no issue files |
| 12-summary | `issues/README.md` — no issue files |
| 13-system-prompt | `issues/README.md` — no issue files |
| 14-review-findings | `issues/README.md` — no issue files |

---

## Summary

| Series | Issues |
|--------|--------|
| 02-prompt-master-(fixed) | 26 |
| 04-fees-extraction | 10 |
| 05-templates-(tier-3) | 3 |
| 06-program-taxonomy | 3 |
| 07-enum-mappings | 2 |
| 08-cn-en-system-prompt | 1 |
| 03/09-14 | 0 each |
| **Total** | **45** |

