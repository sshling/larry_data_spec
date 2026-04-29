# G5 Map Coordinates / 地理坐标


## Field ID
G5

## Section
G-Location

## EN Label
Map Coordinates

## ZH Label
地理坐标

## Tier
2

## Source
COMPUTED

## Expected Format
Lat,Long

## Prompt (Chinese)

```
[COMPUTED FIELD] 使用百度/高德地图API对G4地址进行地理编码获取坐标。请勿使用LLM。
```

## Fallback Prompt

```
[不需要提示]
```

## Validation Rule
Decimal lat,long

## Example Response
29.6825,106.7245

## Hallucination Risk
N/A

## Cross-Validation
Geocode from G4

## Batch Group
7

## Notes
Use Baidu Maps API. LLMs hallucinate coordinates.

> src: 02R069
