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

## Format
Percentage (0-100)

## Route
A: DIRECT

## Prompt (Chinese)

```
请查询"{college_name}"最近一年的专升本率（普通专升本录取率）。

仅返回百分比数字（如35.5）。
如果有明确数据来源（如年度质量报告、官网公示），优先使用。
如果没有公开数据，回答"未知"。
```

## Fallback

—

## Validation Rule
0-100 range. Flag if >80%. "未知" → NULL.

## Example Response
35.5

## Hall.
MEDIUM

## Batch
2

## CN→EN Translation Prompt (for Claude/GPT)

```
— (not applicable: direct/EN response)
```

> src: 03-Row14
