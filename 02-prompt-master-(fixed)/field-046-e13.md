# E13 Part-Time Work Policy / 留学生勤工助学政策


## Field ID
E13

## Section
E-IntlSvc

## EN Label
Part-Time Work Policy

## ZH Label
留学生勤工助学政策

## Tier
1

## Source
LLM

## Expected Format
Structured

## Prompt (Chinese)

```
"{college_name}"对留学生兼职/勤工助学的政策是什么？请按格式回答（严格用竖线|分隔）：是否允许(是/否/有条件)|允许类型(校内/校外/两者)|每周时限(小时)|需要审批(是/否)。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"留学生能做兼职吗？
```

## Validation Rule
Structured or "未知"

## Example Response
有条件|校内|10|是

## Hallucination Risk
M

## Cross-Validation
If E1=3→"不适用"

## Batch Group
5

## Notes
NEW. Top-3 question from intl students. Chinese law allows with school approval, varies by college.

> src: 02R052
