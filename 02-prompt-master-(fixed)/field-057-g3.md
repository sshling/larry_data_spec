# G3 District / 区/县


## Field ID
G3

## Section
G-Location

## EN Label
District

## ZH Label
区/县

## Tier
2

## Source
LLM

## Expected Format
Text

## Prompt (Chinese)

```
"{college_name}"位于哪个区/县？如在开发区请同时标注。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"在哪个区？
```

## Validation Rule
District or "未知"

## Example Response
两江新区

## Hallucination Risk
M

## Cross-Validation
Must be within G2 city

## Batch Group
7

## Notes
—

> src: 02R067
