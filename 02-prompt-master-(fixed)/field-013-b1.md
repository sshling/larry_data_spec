# B1 National "Double High" Status / 双高计划


## Field ID
B1

## Section
B-Quality

## EN Label
National "Double High" Status

## ZH Label
双高计划

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"是否入选了国家"双高计划"？请只返回选项编号。
1. 未入选
2. 高水平学校建设单位A档
3. 高水平学校建设单位B档
4. 高水平学校建设单位C档
5. 高水平专业群建设单位A档
6. 高水平专业群建设单位B档
7. 高水平专业群建设单位C档
8. 不确定
```

## Fallback Prompt

```
"{college_name}"是双高计划院校吗？请回答1-8。
```

## Validation Rule
Integer 1-8

## Example Response
1

## Hallucination Risk
M

## Cross-Validation
Cross-ref MOE 197 list

## Batch Group
2

## Notes
Added option 8. Verify tier against official list.

> src: 02R016
