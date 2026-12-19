# Legacy Basket Numeric Handling Research

## 1. Overview

This document records the investigation of numeric input handling in Wolt's Legacy Basket API.

The research focused on quantity validation, numeric input types, price-related fields, and potential arithmetic weaknesses.

The investigation was conducted through HTTP request observation and frontend code analysis.

No confirmed integer overflow vulnerability was established.

---

## 2. Target Endpoint

The endpoint examined during this research was:

`POST /order-xp/v1/baskets`

This endpoint was associated with the Legacy Basket implementation.

The frontend-related fields examined included:

- `count`
- `price`
- `base_price`
- `end_amount`

The `count` field received particular attention because quantity values may influence item totals and purchase calculations.

---

## 3. Numeric Input Testing

Several input categories were considered during the investigation.

| Input Category | Example |
|---|---|
| Negative integer | `-1` |
| Zero | `0` |
| Decimal | `0.1` |
| Normal integer | `2` |
| Larger integer | `49`, `99`, `100` |
| Decimal quantity | `1.5` |
| Numeric string | `"1"` |
| Boolean | `true` |
| Null | `null` |
| Array | `[]` |
| Object | `{}` |

The objective was to understand how the endpoint handled different representations of quantity values.

The exact response for every individual input was not preserved in the available research records.

Therefore, no universal acceptance or rejection behavior is claimed.

---

## 4. Negative Quantity Observation

During the earlier investigation, a negative quantity such as `-99` was recalled as producing a validation response equivalent to:

`Input should be greater than 0`

This suggests that the tested negative quantity was rejected.

However, this observation does not establish the complete validation implementation or prove that all negative values are rejected in every request context.

---

## 5. Quantity Limit Observation

An approximate quantity restriction in the range of 99–150 was recalled during the investigation.

The exact limit was not reliably recorded.

This should be treated as an approximate application-level quantity restriction.

It should not be confused with the numeric boundaries of an integer data type.

For example, an application may restrict a purchase to 99 items even if its underlying numeric type supports much larger values.

---

## 6. Request Concurrency

The research script material included a `ThreadPoolExecutor` configuration with:

`max_workers=5`

This indicates that concurrent request execution was included in the visible script.

However, the complete original script and its execution evidence were not preserved.

Some fragments also referred to a larger request loop, but there is insufficient evidence to establish that a complete 320-request incrementing test was successfully executed.

Consequently, this research does not claim that concurrent requests caused:

- Duplicate basket items.
- Lost updates.
- Incorrect quantities.
- Price inconsistencies.
- Race conditions.

These outcomes were not confirmed.

---

## 7. Potential Security Research Areas

The Legacy Basket investigation considered the following areas:

### 7.1 Quantity Validation

Whether negative, zero, decimal, or unusually large quantities are handled correctly.

### 7.2 Numeric Type Handling

Whether numeric strings, booleans, null values, arrays, or objects produce unexpected behavior.

### 7.3 Arithmetic Boundaries

Whether quantity and price calculations can exceed the limits of the underlying numeric representation.

### 7.4 Price Consistency

Whether the backend independently calculates and validates item totals rather than trusting client-provided values.

### 7.5 Concurrent Updates

Whether simultaneous cart operations are handled consistently.

These were research areas, not confirmed vulnerabilities.

---

## 8. Evidence Limitations

The available research records do not preserve:

- Every individual API response.
- A complete original copy of the testing script.
- Complete execution output for all test cases.
- The backend numeric data types.
- The exact quantity restriction.
- Evidence of a successful arithmetic overflow.

The documentation therefore distinguishes recalled observations from confirmed technical evidence.

---

## 9. Conclusion

The Legacy Basket investigation provided useful observations about numeric input handling.

The most notable recalled observation was the rejection of a negative quantity with a validation message equivalent to `Input should be greater than 0`.

The investigation also considered different input types, approximate quantity restrictions, and concurrent request execution.

However, no reproducible integer overflow, underflow, race condition, or price manipulation vulnerability was established.

The Legacy Basket research remains a documented investigation of numeric validation and potential security boundaries.
