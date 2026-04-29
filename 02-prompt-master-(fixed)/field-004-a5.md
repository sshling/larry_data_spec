# A5 Institution Level / 办学层次


## Field ID
A5

## Section
A-Identity

## EN Label
Institution Level

## ZH Label
办学层次

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"的办学层次是以下哪一种？请只返回选项编号。
1. 高职专科
2. 职业本科
3. 技师学院
4. 不确定
```

## Fallback Prompt

```
"{college_name}"是高职专科还是职业本科？请回答1/2/3/4。
```

## Validation Rule
Integer 1-4

## Example Response
1

## Hallucination Risk
L

## Cross-Validation
If 2→C9 must be 2 or 3

## Batch Group
1

## Notes
—

> src: 02R006
