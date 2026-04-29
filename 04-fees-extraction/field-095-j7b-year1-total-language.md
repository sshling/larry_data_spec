# J7b Year 1 Total — Language Prep Year / 首年总费用（语言预科）


## Field ID
J7b

## Section
J-Fees

## EN Label
Year 1 Total — Language Prep Year

## ZH Label
首年总费用（语言预科）

## Tier
1

## Format
RMB + USD + THB

## Route
COMPUTED

## Prompt (Chinese)

```
[COMPUTED] Language preparation year (for students who need Chinese training before degree):
J2b (language tuition, annualized) + J3 (accommodation — if per-type, use 4-person price as standard; if range, use midpoint; label as estimate) + J5 (insurance template: ~800) + (J9m × 10 months)

Convert to USD and THB at current rates.

Display only if J2b ≠ "无". If college doesn't offer language prep, this field = N/A.
```

## Fallback

—

## Validation Rule
RMB | USD | THB or "N/A"

## Example Response
22,050 RMB | $3,063 USD | ฿110,250 THB

## Hall.
N/A

## Batch
—

## Notes

**显示条件**：仅当 J2b ≠ `"无"` 时显示。若院校不提供语言预科，此字段 = N/A。

> src: 04R015
