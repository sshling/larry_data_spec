# J2b Language Program Tuition / 汉语培训学费


## Field ID
J2b

## Section
J-Fees

## EN Label
Language Program Tuition

## ZH Label
汉语培训学费

## Tier
1

## Format
Integer RMB (per semester or year)

## Route
A: DIRECT

## Prompt (Chinese)

```
"{college_name}"留学生汉语培训/预科课程学费是多少？

请返回格式：费用|计费周期
费用：只返回一个数字（元）
计费周期：学期 或 学年 或 总计

例如：8000|学期

如不提供汉语培训请回答"无"。如不确定请回答"未知"。
```

## Fallback

```
"{college_name}"留学生学中文多少钱？
```

## Validation Rule
N|period (e.g. 8000|学期) or "无" or "未知". Single number, NO ranges.

## Example Response
8000|学期

## Hall.
M

## Batch
F

> src: 04R009
