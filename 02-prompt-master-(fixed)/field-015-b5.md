# B5 Bachelor's Upgrade Rate / 专升本率


## Field ID
B5

## Section
B-Quality

## EN Label
Bachelor's Upgrade Rate

## ZH Label
专升本率

## Tier
1

## Source
LLM

## Expected Format
Percentage (0-100)

## Prompt (Chinese)

```
请查询"{college_name}"最近一年的专升本率（普通专升本录取率）。

仅返回百分比数字（如35.5）。
如果有明确数据来源（如年度质量报告、官网公示），优先使用。
如果没有公开数据，回答"未知"。
```

## Fallback Prompt

—

## Validation Rule
0-100 range. Flag if >80% (verify). "未知" → NULL.

## Example Response
35.5

## Hallucination Risk
MEDIUM — some colleges publish prominently, others do not

## Cross-Validation
Range 0-100. Cross-check with B1 tier.

## Batch Group
2

## Notes
—

> src: 02R018
