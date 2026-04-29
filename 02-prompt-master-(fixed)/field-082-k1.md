# K1 Graduate Employment Rate / 就业率


## Field ID
K1

## Section
K-Outcomes

## EN Label
Graduate Employment Rate

## ZH Label
就业率

## Tier
1

## Source
LLM

## Expected Format
Percentage

## Prompt (Chinese)

```
"{college_name}"最近一届毕业生就业率是多少？请只返回百分比数字。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"就业率是多少？
```

## Validation Rule
Number 50-100 or "未知"

## Example Response
95.6

## Hallucination Risk
H

## Cross-Validation
Chinese colleges rarely <85%

## Batch Group
11

## Notes
⚠️ Data freshness + self-reported

> src: 02R095
