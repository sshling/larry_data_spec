# E8 English Language Support / 英语服务能力


## Field ID
E8

## Section
E-IntlSvc

## EN Label
English Language Support

## ZH Label
英语服务能力

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"的英语服务能力如何？请只返回选项编号。
1. 全英文服务
2. 部分英文服务
3. 仅中文
4. 不确定
```

## Fallback Prompt

```
"{college_name}"能提供英文服务吗？1-4。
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

> src: 02R048
