# H3 Campus Security / 校园管理模式


## Field ID
H3

## Section
H-Livability

## EN Label
Campus Security

## ZH Label
校园管理模式

## Tier
2

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"的校园管理模式？请只返回选项编号。
1. 封闭式（刷卡进出）
2. 半开放
3. 开放式
4. 不确定
```

## Fallback Prompt

```
"{college_name}"是封闭式管理吗？1-4。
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
8

## Notes
—

> src: 02R080
