# J3 Accommodation Fee / 住宿费


## Field ID
J3

## Section
J-Fees

## EN Label
Accommodation Fee

## ZH Label
住宿费

## Tier
1

## Format
Structured: type:price or range or single

## Route
A: DIRECT

## Prompt (Chinese)

```
"{college_name}"留学生住宿费是多少元/年？

请按以下优先级回答：

1. 如果知道不同房型的具体价格，请用格式：房型:价格（逗号分隔）
   例如：2人间:2400,4人间:1200,6人间:800

2. 如果只知道价格范围，请返回范围：例如 800-2400

3. 如果只知道一个标准价格，请返回数字：例如 1200

只返回数字和格式，不需要单位和说明文字。
如不确定请回答"未知"。
```

## Fallback

```
"{college_name}"住宿费多少？不同房型分别多少？
```

## Validation Rule
"type:price,..." or "min-max" or single number or "未知"

## Example Response
4人间:1200,6人间:800

## Hall.
M

## Batch
F

## Notes

**格式优先级**：分房型（如 `2人间:2400,4人间:1200`） > 范围（如 `800-2400`） > 单一价格（如 `1200`）。

> src: 04R004
