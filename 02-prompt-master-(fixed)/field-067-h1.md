# H1 Halal Food Availability / 清真餐饮


## Field ID
H1

## Section
H-Livability

## EN Label
Halal Food Availability

## ZH Label
清真餐饮

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"校内是否有清真餐饮？请只返回选项编号。
1. 有清真食堂/窗口
2. 主食堂有清真选项
3. 仅校外有
4. 无
5. 不确定
```

## Fallback Prompt

```
"{college_name}"有清真食堂吗？1-5。
```

## Validation Rule
Integer 1-5

## Example Response
5

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
8

## Notes
Critical for Muslim students

> src: 02R078
