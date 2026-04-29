# J8 Payment Methods / 缴费方式


## Field ID
J8

## Section
J-Fees

## EN Label
Payment Methods

## ZH Label
缴费方式

## Tier
1

## Format
Multi-select

## Route
A: DIRECT

## Prompt (Chinese)

```
"{college_name}"留学生学费可以通过以下哪些方式缴纳？返回适用的编号，逗号分隔。
1. 国际银行电汇 (International bank wire transfer)
2. 第三方支付平台（如Flywire等）
3. 到校后现金/刷卡 (Cash/card on arrival)
4. 微信/支付宝 (WeChat Pay/Alipay)
5. 通过代理机构代缴 (Through authorized agent)
6. 不确定
```

## Fallback

```
"{college_name}"留学生怎么交学费？
```

## Validation Rule
Comma-sep integers or "未知"

## Example Response
1,3

## Hall.
M

## Batch
F

> src: 04R006
