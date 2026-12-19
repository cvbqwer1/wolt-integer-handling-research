# Numeric Validation and Integer Boundaries

## 1. Overview

This document records research into numeric input validation, quantity restrictions, and integer boundaries during the Wolt security research project.

The investigation focused on understanding how numeric values were represented and whether unexpected values could pass through the observed application interfaces.

The research covered:

- Negative numbers.
- Zero and decimal values.
- Large numeric values.
- Unexpected input types.
- Quantity restrictions.
- Generic integer boundaries.
- Potential validation inconsistencies.

No confirmed integer overflow vulnerability was established.

---

## 2. Legacy Basket Endpoint

The legacy basket investigation focused on:

`POST /order-xp/v1/baskets`

The frontend-related numeric fields examined included:

- `count`
- `price`
- `base_price`
- `end_amount`

The `count` field was a primary focus because quantity values can influence item calculations and purchase totals.

### 2.1 Input Categories

The following input categories were considered during testing:

| Category | Example |
|---|---|
| Negative integer | `-1` |
| Zero | `0` |
| Decimal | `0.1` |
| Normal integer | `2` |
| Larger integer | `49`, `99`, `100` |
| Decimal quantity | `1.5` |
| String | `"1"` |
| Boolean | `true` |
| Null | `null` |
| Array | `[]` |
| Object | `{}` |

The purpose was to observe how the application handled different numeric representations and unexpected input types.

The exact response for every individual test value was not preserved in the available research notes. Therefore, this document does not claim that all values were accepted or rejected.

### 2.2 Negative Quantity Observation

During the earlier testing, a negative quantity such as `-99` was recalled as producing a validation response equivalent to:

`Input should be greater than 0`

This suggests that the tested negative value was rejected.

However, this observation does not establish the complete backend validation implementation or its behavior for every possible input.

---

## 3. Quantity Restrictions

During the legacy basket investigation, a quantity limit was observed or recalled in the approximate range of 99–150.

The exact limit was not reliably recorded.

This observation should be treated as an approximate business constraint, not as evidence of an integer boundary.

A business quantity limit and an integer type boundary are different concepts.

For example:

- A maximum purchase quantity of 99 is an application-level restriction.
- A signed 8-bit integer maximum of 127 is a numeric representation boundary.

An application may enforce a much smaller limit than the underlying numeric type allows.

---

## 4. Generic Integer Boundaries

The following values were used as educational references when studying integer overflow and underflow.

| Integer Type | Minimum | Maximum |
|---|---:|---:|
| Signed 8-bit | -128 | 127 |
| Unsigned 8-bit | 0 | 255 |
| Signed 16-bit | -32,768 | 32,767 |
| Unsigned 16-bit | 0 | 65,535 |
| Signed 32-bit | -2,147,483,648 | 2,147,483,647 |
| Unsigned 32-bit | 0 | 4,294,967,295 |
| Signed 64-bit | -9,223,372,036,854,775,808 | 9,223,372,036,854,775,807 |

These are standard numeric boundaries for the respective integer types.

They are not evidence that Wolt uses any particular integer type for basket quantities, prices, or database fields.

---

## 5. Potential Numeric Validation Issues

The investigation considered several possible classes of numeric-handling problems.

### 5.1 Integer Overflow

Integer overflow can occur when an arithmetic operation produces a value outside the representable range of an integer type.

Potential examples include:

- Quantity multiplied by unit price.
- Accumulated item quantities.
- Large totals.
- Backend calculations involving bounded integer types.

No such overflow was confirmed in the tested Wolt behavior.

### 5.2 Integer Underflow

Underflow can occur when arithmetic produces a value below the minimum representable range.

Negative quantities and subtraction-related calculations were considered relevant research areas.

No confirmed underflow was established.

### 5.3 Decimal Precision and Truncation

Decimal values may be rounded, truncated, or converted between numeric representations.

This is relevant to weighted products and price calculations.

The frontend analysis identified rounding and BigDecimal-like serialization behavior, but did not establish a backend precision vulnerability.

### 5.4 Type Confusion

The investigation also considered whether fields expected to contain numbers might behave differently when supplied with:

- Numeric strings.
- Booleans.
- Null values.
- Arrays.
- Objects.

The exact backend behavior for every input type was not fully documented.

---

## 6. Frontend Quantity Validation

The frontend analysis identified the following quantity-related variables:

- `quantityLeft`
- `maxQuantityPerPurchase`

These variables appeared in cart restoration or reload-related logic.

They suggest that the frontend considers remaining availability and maximum purchase quantity when handling cart items.

However, frontend-side restrictions do not prove that the backend independently enforces the same constraints.

The backend validation behavior remained unverified.

---

## 7. Testing Limitations

Several limitations affected the investigation:

1. Not every individual test response was preserved.
2. The exact legacy quantity cap was not reliably recorded.
3. The backend numeric data types were unknown.
4. Static frontend analysis could not establish backend arithmetic behavior.
5. No reproducible transaction impact from numeric manipulation was demonstrated.

For these reasons, the research avoids claiming that a vulnerability exists based only on theoretical numeric boundaries.

---

## 8. Security Assessment

The research identified numeric validation as an important area for investigation, particularly around:

- Negative quantity handling.
- Maximum purchase quantity.
- Decimal input processing.
- Unexpected input types.
- Price and quantity arithmetic.
- Frontend/backend validation consistency.

The available observations did not demonstrate a confirmed integer overflow, underflow, or validation bypass.

A security finding would require reproducible evidence showing that a numeric input causes an actual security impact within the authorized testing scope.

---

## 9. Conclusion

The legacy basket investigation provided observations about numeric input handling and negative quantity rejection.

The frontend analysis also identified quantity-related restrictions and numeric conversion logic.

However, the exact backend numeric types and complete validation behavior remained unknown.

The main outcome of this phase was a documented set of observations, testing limitations, and potential research directions rather than a confirmed vulnerability.
