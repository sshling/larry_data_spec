# I2 Faculty Count / 教职工总数


## Field ID
I2

## Section
I-Enrollment

## EN Label
Faculty Count

## ZH Label
教职工总数

## Tier
—

## Source
LLM

## Expected Format
Integer

## Prompt (Chinese)

```
请查询"{college_name}"的教职工总数（包括行政人员和教师）。

仅返回数字。如果不确定，回答"未知"。
```

## Fallback Prompt

—

## Validation Rule
—

## Example Response
—

## Hallucination Risk
—

## Cross-Validation
I2 >= I3 (teaching staff is subset of total)

## Batch Group
—

## Notes
—

> src: 02R087
