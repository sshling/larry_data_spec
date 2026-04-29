# E4 Visa Support / 签证类型


## Field ID
E4

## Section
E-IntlSvc

## EN Label
Visa Support

## ZH Label
签证类型

## Tier
1

## Source
TEMPLATE

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"为留学生提供哪种签证支持？请只返回选项编号。
1. X1签证（长期>180天）
2. X2签证（短期≤180天）
3. 两者都支持
4. 不确定
```

## Fallback Prompt

```
"{college_name}"支持什么签证？1-4。
```

## Validation Rule
Integer 1-4

## Example Response
4

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
5

## Notes
—

> src: 02R044
