# Frontend Arithmetic and Numeric Handling

## 1. Overview

This document records static analysis of Wolt's frontend JavaScript bundles, focusing on numeric handling, pricing calculations, quantity processing, rounding behavior, and checkout payload construction.

The purpose was to understand how numeric values move through the frontend before being submitted to backend APIs.

The analysis focused on three JavaScript modules:

| Module ID | Observed Role |
|---|---|
| `627043` | Pricing and item arithmetic |
| `789115` | Checkout payload construction |
| `549183` | BigDecimal-like numeric serialization |

These observations describe frontend behavior only. They do not establish how the backend validates or processes the same values.

---

## 2. Pricing Arithmetic — Module 627043

Module `627043` contained frontend pricing-related calculations.

The analysis identified different calculation paths depending on the item type.

### 2.1 Per-Unit Item Calculation

For regular per-unit items, the calculation followed the general pattern:

`unit_price × quantity`

This means the displayed or calculated item amount depends on both the unit price and the selected quantity.

Potential areas of interest during security research:

- Large quantity values.
- Unexpected numeric types.
- Decimal quantities.
- Rounding differences between frontend and backend.
- Differences between calculated and submitted amounts.

No confirmed arithmetic overflow was established.

### 2.2 Weighted Item Calculation

A separate calculation path was observed for weighted items.

The frontend performed calculations involving quantity and unit weight, with rounding applied to the result.

This is relevant because weighted products may involve decimal quantities rather than simple integer quantities.

Potential areas of interest:

- Decimal precision.
- Rounding behavior.
- Quantity-to-weight conversion.
- Differences between frontend calculations and backend calculations.

The presence of rounding does not independently demonstrate a vulnerability.

### 2.3 Quantity Aggregation

The analysis also identified quantity-related operations, including aggregation and conversion.

These operations matter because a value can pass through multiple calculations before becoming part of a cart or checkout payload.

The main research question was whether different calculation stages could produce inconsistent numeric results.

---

## 3. Rounding Behavior

The frontend used JavaScript rounding operations, including `Math.round()`.

Rounding can create differences when the frontend and backend use different numeric representations or rounding rules.

Relevant cases for further research include:

- Decimal values near rounding boundaries.
- Repeated calculations.
- Conversion between integer and decimal representations.
- Values with more decimal places than expected.

No confirmed frontend/backend rounding mismatch was established during this research.

---

## 4. Checkout Payload Construction — Module 789115

Module `789115` was identified as containing checkout-related payload construction logic.

The analysis identified a function/export named `Zi`.

This code mapped item and pricing information into a checkout-related structure containing `purchase_plan`.

This was important because it provided insight into how frontend cart and pricing information could be represented when preparing checkout data.

Research questions:

1. Which item fields are included in `purchase_plan`?
2. Are calculated prices reused or recalculated?
3. Does the backend independently validate submitted amounts?
4. Can quantity and price values become inconsistent between cart and checkout?

Static analysis alone could not answer all these backend-related questions.

---

## 5. BigDecimal-Like Serialization — Module 549183

Module `549183` contained numeric serialization logic resembling a BigDecimal representation.

The observed structure used two fields:

- `value`
- `decimal_places`

Example:

```json
{
  "value": "1570",
  "decimal_places": 2
}
```

This representation corresponds to the decimal value `15.70`.

The numeric value is stored separately from its decimal precision.

### 5.1 Encoding

The observed encoding logic included:

- Rounding to six decimal places.
- Scaling the value by one million.
- Converting the scaled value into an integer-like representation.
- Using JavaScript `BigInt` to construct a string representation.

The observed rounding expression was equivalent to:

`Math.round(1e6 * value) / 1e6`

This behavior is relevant when investigating precision loss and numeric conversion.

### 5.2 Decoding

The decoding path converted the serialized representation back into a JavaScript `Number`.

This matters because JavaScript numbers use IEEE 754 double-precision floating-point representation.

### 5.3 JavaScript Safe Integer Boundary

JavaScript's maximum safe integer is:

`9007199254740991`

This is equivalent to:

`2^53 - 1`

Integer values above this boundary cannot all be represented exactly using JavaScript's standard `Number` type.

Potential research questions:

- Does a large serialized value lose precision when decoded?
- Is the value converted to `Number` before validation?
- Does the backend preserve the original numeric representation?
- Are frontend and backend calculations consistent?

These are areas for further investigation, not confirmed vulnerabilities in Wolt.

---

## 6. Quantity Constraints

The frontend analysis identified quantity-related variables:

- `quantityLeft`
- `maxQuantityPerPurchase`

These were observed in cart restoration or reload-related logic.

Their presence indicates that the frontend considers remaining quantity and maximum purchase quantity when processing cart items.

However, frontend restrictions should not be treated as proof of backend enforcement.

A security assessment would need to establish whether equivalent restrictions are independently enforced by the backend.

---

## 7. Security-Relevant Research Areas

The following areas were identified as potentially relevant to numeric-handling security research:

| Research Area | Reason |
|---|---|
| Integer overflow | Large arithmetic values may exceed a numeric type's range |
| Integer underflow | Unexpected negative arithmetic results |
| Precision loss | Conversion between numeric representations |
| Decimal truncation | Loss of fractional precision |
| Rounding inconsistency | Different rounding rules across components |
| Type confusion | Unexpected strings, booleans, or other input types |
| Quantity validation | Differences between frontend restrictions and backend enforcement |
| Price inconsistency | Differences between calculated and submitted amounts |

No confirmed vulnerability was established in these areas during the documented static analysis.

---

## 8. Methodology

The research used static analysis of downloaded JavaScript bundles and extracted modules.

The process included:

1. Locating relevant module identifiers.
2. Extracting module source code.
3. Reviewing arithmetic expressions.
4. Identifying numeric conversion and serialization logic.
5. Tracing pricing-related data into checkout payload construction.
6. Recording quantity-related variables and constraints.
7. Separating observed frontend behavior from unverified backend assumptions.

The extracted modules were reviewed as research artifacts. Their presence in a frontend bundle does not prove that the corresponding backend behavior is identical.

---

## 9. Limitations

This research did not establish:

- The backend database numeric types.
- The backend arithmetic implementation.
- Whether backend validation uses the same rounding rules.
- Whether large numeric values can affect real transactions.
- Whether a frontend numeric conversion can be exploited through a real API request.

A confirmed security finding would require reproducible evidence of an actual security impact within authorized testing scope.

---

## 10. Conclusion

The frontend analysis identified several important numeric-handling components:

- Pricing calculations in module `627043`.
- Checkout payload construction in module `789115`.
- BigDecimal-like serialization in module `549183`.
- Quantity-related constraints involving `quantityLeft` and `maxQuantityPerPurchase`.

These findings provide a map of frontend numeric processing and identify areas where further backend validation research could be relevant.

At the end of this research phase, no confirmed integer overflow vulnerability or other exploitable numeric-handling issue had been demonstrated.
