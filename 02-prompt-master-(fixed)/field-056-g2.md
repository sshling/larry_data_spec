# G2 City / 城市


## Field ID
G2

## Section
G-Location

## EN Label
City

## ZH Label
城市

## Tier
1

## Source
LLM

## Expected Format
Text

## Prompt (Chinese)

```
"{college_name}"位于哪个地级市？请只返回城市名称。如不确定请回答"未知"。
请用英文城市名回答（如Chongqing, Chengdu, Shenzhen）。
```

## Fallback Prompt

```
"{college_name}"在哪个城市？
```

## Validation Rule
City name or "未知"

## Example Response
重庆市

## Hallucination Risk
L

## Cross-Validation
Must be consistent with G1 (province)

## Batch Group
—

## Notes
—

> src: 02R066
