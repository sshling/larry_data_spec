# G8 City Classification / 城市等级


## Field ID
G8

## Section
G-Location

## EN Label
City Classification

## ZH Label
城市等级

## Tier
1

## Source
COMPUTED

## Expected Format
Enum 1-5

## Prompt (Chinese)

```
[COMPUTED FIELD] 根据G2城市名从城市等级对照表自动查询。一线(北上广深)=1, 新一线=2, 二线=3, 三线=4, 四线+=5。
```

## Fallback Prompt

```
[不需要提示]
```

## Validation Rule
Integer 1-5

## Example Response
2

## Hallucination Risk
N/A

## Cross-Validation
Lookup from G2

## Batch Group
7

## Notes
Static lookup table. 100% deterministic.

> src: 02R070
