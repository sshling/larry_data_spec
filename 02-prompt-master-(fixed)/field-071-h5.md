# H5 Campus Wi-Fi & IT / 数字基础设施


## Field ID
H5

## Section
H-Livability

## EN Label
Campus Wi-Fi & IT

## ZH Label
数字基础设施

## Tier
2

## Source
LLM

## Expected Format
Integer list

## Prompt (Chinese)

```
"{college_name}"的数字设施包含以下哪些？返回编号，逗号分隔。
1.全校WiFi 2.在线学习平台 3.电脑机房 4.智慧校园一卡通
如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有校园WiFi吗？
```

## Validation Rule
Comma-sep integers or "未知"

## Example Response
未知

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
8

## Notes
—

> src: 02R082
