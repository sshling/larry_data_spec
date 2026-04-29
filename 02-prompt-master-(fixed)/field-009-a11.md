# A11 Official Website / 官方网站


## Field ID
A11

## Section
A-Identity

## EN Label
Official Website

## ZH Label
官方网站

## Tier
1

## Source
LLM

## Expected Format
URL

## Prompt (Chinese)

```
请提供"{college_name}"的官方网站主页URL。只返回URL。如不确定，请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"的官网URL？
```

## Validation Rule
Valid URL or "未知"

## Example Response
https://www.cqhl.net

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
1

## Notes
Validate: HTTP HEAD check

> src: 02R011
