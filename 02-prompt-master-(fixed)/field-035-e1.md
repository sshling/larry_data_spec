# E1 International Student Enrollment Status / 是否招留学生


## Field ID
E1

## Section
E-IntlSvc

## EN Label
International Student Enrollment Status

## ZH Label
是否招留学生

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"目前的留学生招收状态？请只返回选项编号。
1. 正在招收
2. 有资格但未招收
3. 无资格
4. 不确定
```

## Fallback Prompt

```
"{college_name}"现在招留学生吗？1-4。
```

## Validation Rule
Integer 1-4

## Example Response
1

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
5

## Notes
—

> src: 02R041
