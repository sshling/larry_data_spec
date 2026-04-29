# G13 Estimated Monthly Living Cost / 月生活费(元)


## Field ID
G13

## Section
G-Location

## EN Label
Estimated Monthly Living Cost

## ZH Label
月生活费(元)

## Tier
1

## Source
COMPUTED

## Expected Format
RMB Range

## Prompt (Chinese)

```
[COMPUTED FIELD] 根据G2城市名从城市生活成本数据库查询留学生月均生活费范围。
```

## Fallback Prompt

```
[不需要提示]
```

## Validation Rule
Range (e.g., 1500-2500)

## Example Response
1500-2500

## Hallucination Risk
N/A

## Cross-Validation
City cost-of-living DB

## Batch Group
7

## Notes
Database lookup. More reliable than LLM.

> src: 02R075
