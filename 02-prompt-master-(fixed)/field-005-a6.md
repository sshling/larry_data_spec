# A6 Public / Private / 办学性质


## Field ID
A6

## Section
A-Identity

## EN Label
Public / Private

## ZH Label
办学性质

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"的办学性质是以下哪一种？请只返回选项编号。
1. 公办
2. 民办
3. 中外合作办学
4. 不确定
```

## Fallback Prompt

```
"{college_name}"是公办还是民办？请回答1/2/3/4。
```

## Validation Rule
Integer 1-4

## Example Response
2

## Hallucination Risk
L

## Cross-Validation
—

## Batch Group
1

## Notes
—

> src: 02R007
