# C1 Total Programs Offered / 招生专业数


## Field ID
C1

## Section
C-Programs

## EN Label
Total Programs Offered

## ZH Label
招生专业数

## Tier
1

## Source
LLM

## Expected Format
Integer

## Prompt (Chinese)

```
"{college_name}"目前开设多少个招生专业？请只返回数字。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有多少个专业？
```

## Validation Rule
Integer >0 or "未知"

## Example Response
28

## Hallucination Risk
H

## Cross-Validation
Should ≈ count of C2 lines

## Batch Group
3

## Notes
[KEPT]

> src: 02R020
