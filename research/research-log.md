# Wolt Numeric Handling
 Research — Research Log

**Research Duration:** Approximately 21 Days
**Research Period:** December 2026
**Research Type:** Independent Web Application Security Research
**Primary Focus:** Numeric Handling, Frontend Arithmetic, Cart Architecture, and Business Logic
**Status:** Active Testing Concluded — Documentation Phase

---

## 1. Research Background

This research began with an investigation into potential numeric-handling weaknesses in Wolt's cart functionality.

The initial hypothesis was that unexpected numeric values, quantity manipulation, arithmetic operations, or inconsistencies between frontend and backend validation might lead to unexpected cart behavior.

The investigation gradually expanded from the Legacy Basket API to frontend checkout calculations and the newer Cart architecture.

The main objective was to understand how quantities and prices were represented, calculated, serialized, and processed throughout the frontend application.

No vulnerability was assumed to exist.

---

## 2. Phase 1 — Legacy Basket Investigation

**Focus:** Numeric handling and quantity validation.

### Endpoint

`POST /order-xp/v1/baskets`

The investigation examined the basket request structure and identified fields including:

- `count`
- `price`
- `base_price`
- `end_amount`

The frontend schema represented `count` and `price` as JavaScript `number` values.

### Input Testing

The following input categories were considered:

| Input | Category |
|---|---|
| `-1` | Negative integer |
| `0` | Zero |
| `0.1` | Decimal |
| `2` | Positive integer |
| `49` | Larger quantity |
| `99` | Boundary candidate |
| `100` | Boundary candidate |
| `1.5` | Fractional quantity |
| `"1"` | Numeric string |
| `true` | Boolean |
| `null` | Null |
| `[]` | Array |
| `{}` | Object |

A negative quantity was recalled as producing a validation response equivalent to:

`Input should be greater than 0`

This suggests that the tested negative value was rejected.

However, the original raw response and complete request/response evidence are not currently preserved.

### Quantity Limit Investigation

During repeated-add testing, a cart quantity limit was encountered or recalled.

The approximate remembered range was 99–150.

The exact configured limit has not been independently verified.

This is important because a business-level quantity limit is not the same as an integer data-type boundary.

The research did not establish whether the limit prevented all potentially interesting arithmetic behavior or whether the backend used a particular integer representation.

### Script Notes

A script named `OVERFLOW.PY` was used or discussed in connection with the Legacy Basket API.

The available pasted version was incomplete or contained fragments from different versions.

Its visible implementation included:

- Python HTTPX.
- A Legacy Basket request payload.
- The `count` field.
- Five concurrent requests using a count represented as `"1"`.

Other fragments referred to a larger request loop, including request numbering up to 320.

Because the complete original script and execution history are unavailable, a successful 320-request incrementing test cannot be confirmed.

No integer overflow was demonstrated.

---

## 3. Phase 2 — Frontend JavaScript Reconnaissance

**Focus:** Understanding frontend implementation and discovering relevant application logic.

The research expanded beyond direct API testing.

Publicly accessible frontend JavaScript resources were downloaded and examined.

Tools and techniques included:

- Browser Developer Tools.
- JavaScript bundle inspection.
- `wget`.
- Python text processing.
- Regular expressions.
- `grep`.
- Wayback Machine and public asset discovery.

One downloaded JavaScript bundle was:

`wolt-30860.js`

The file was approximately 3 MB.

The purpose of the analysis was to identify relevant modules, API paths, numeric structures, and frontend calculations.

This stage provided a better understanding of the application's internal cart-related implementation.

---

## 4. Phase 3 — Frontend Arithmetic Investigation

**Focus:** Price calculations and quantity processing.

Static analysis identified several numeric-processing paths.

### Module 627043 — Item Price Calculation

The investigation identified a pricing function associated with module `627043`.

Observed operations included:

- Selecting item pricing information.
- Multiplying per-unit price by quantity.
- Handling weighted items through a separate calculation.
- Applying rounding through `Math.round()`.

The per-unit calculation included an operation equivalent to:

`unit_price × quantity`

The weighted-item path used a different calculation involving weight and price information.

These observations describe frontend behavior only.

They do not establish whether the backend uses the same calculations.

### Quantity Aggregation

Additional frontend logic involved quantity aggregation and conversion.

The investigation considered whether arithmetic operations involving quantity and price could introduce:

- Integer overflow.
- Underflow.
- Precision loss.
- Incorrect rounding.
- Unexpected fractional values.

These remained research hypotheses.

No exploitable arithmetic issue was confirmed.

---

## 5. Phase 4 — Checkout Payload Construction

**Focus:** Understanding how frontend item and pricing information enters checkout requests.

Webpack module `789115` contained a checkout-related payload builder.

The investigated function was associated with constructing a `purchase_plan`.

The analysis examined how item and pricing information was mapped into checkout-related data.

This was important because frontend calculations and checkout payload construction can reveal where values are transformed before being sent to an API.

However, identifying a frontend payload builder does not demonstrate that the backend trusts client-supplied prices.

The critical unanswered question remained:

Does the backend independently validate quantities and recalculate monetary values?

This question was not resolved.

---

## 6. Phase 5 — Quantity Constraints and Clamping

**Focus:** Client-side quantity limits.

Frontend analysis identified quantity-clamping logic involving:

- `quantityLeft`
- `maxQuantityPerPurchase`

These values appeared in a cart restore/reload-related flow.

The investigation examined how the frontend constrained quantities based on available quantity and maximum purchase limits.

This provided additional context about the difference between:

1. Frontend quantity restrictions.
2. Backend input validation.
3. Business-level purchase limits.
4. Numeric data-type boundaries.

These are separate concepts and must not be treated as interchangeable.

The presence of frontend clamping does not establish that backend validation is absent.

---

## 7. Phase 6 — BigDecimal and Numeric Serialization

**Focus:** Decimal representation and JavaScript precision.

The research examined BigDecimal-like structures used in the newer cart implementation.

An observed representation was:

```json
{
  "value": "1570",
  "decimal_places": 2
}
```

This represents a value of 15.70 when interpreted using two decimal places.

### Serialization Observations

The investigated frontend implementation involved:

1. Rounding numeric input to six decimal places.
2. Converting the scaled value into an integer-like string.
3. Using JavaScript `BigInt` for conversion.
4. Storing decimal precision separately.
5. Using JavaScript `Number` in a decoding path.

### Precision Considerations

JavaScript `Number` cannot exactly represent every integer beyond:

`9007199254740991`

This is JavaScript's `Number.MAX_SAFE_INTEGER`.

The conversion path therefore raised a potential precision-loss question for sufficiently large values.

However:

- No backend precision defect was demonstrated.
- No monetary manipulation was demonstrated.
- No evidence established that the backend used the same conversion path.
- No security impact was confirmed.

The frontend serialization behavior was documented as a technical observation, not a vulnerability.

---

## 8. Phase 7 — New Cart Architecture

**Focus:** Mapping the newer cart implementation.

Frontend bundle analysis identified several New Cart API routes.

| Method | Endpoint |
|---|---|
| POST | `/cx/v1/carts/items` |
| PATCH | `/cx/v1/carts/{cartPdrn}/items` |
| GET | `/cx/v1/carts/by-id/{cartPdrn}` |

Other cart-related paths, including feed and upsell operations, were also encountered during bundle analysis.

The route inventory should not be considered exhaustive.

### Module 987379

Module `987379` was associated with an `addItems` method that called:

`POST /cx/v1/carts/items`

### Module 345084

Module `345084` contained cart coordination logic.

The investigation identified references to:

- Queue-based cart operations.
- `enqueueAdd()`.
- `runAdd()`.
- Cart identity handling.
- Add-item request coordination.

The coordinator used a supplied cart identifier rather than establishing that the frontend independently generated a valid cart identifier.

### Dynamic Testing Limitation

The investigation did not obtain a valid `cart_pdrn` and corresponding request context needed to continue dynamic testing.

As a result, the New Cart API architecture was mapped through frontend analysis, but its backend behavior was not fully tested.

---

## 9. Phase 8 — API Documentation and Backend Reconnaissance

**Focus:** Publicly observable API information and possible technology indicators.

Several common documentation paths were checked:

- `/openapi.json`
- `/docs`
- `/redoc`

They returned 404 in the tested context.

This does not establish that no API documentation exists elsewhere.

The research also discussed possible technology indicators, including:

- Python and Uvicorn.
- Kotlin.
- jOOQ.
- PostgreSQL.
- Kafka.

These observations were not sufficient to establish the implementation behind every relevant endpoint.

Technology fingerprints must be treated cautiously because different services, gateways, and infrastructure components may produce different indicators.

No backend integer type or arithmetic implementation was identified.

---

## 10. Phase 9 — Python Module Extraction

**Focus:** Reproducible JavaScript module extraction.

A Python utility named:

`module_extractor.py`

was developed to extract an individual Webpack module from a downloaded JavaScript bundle.

The research used the bundle:

`wolt-30860.js`

The extracted module:

`345084`

was approximately 19 KB.

Two extraction outputs were compared using `cmp`.

The comparison reportedly produced no output, indicating that the compared files were byte-identical.

This helped verify the consistency of the extraction process.

The extraction utility is a research helper and does not itself establish a security vulnerability.

---

## 11. Separate Concurrency Exercise — OVERFLOW2.PY

A separate Python script named `OVERFLOW2.PY` was used as an educational exercise.

Unlike `OVERFLOW.PY`, it targeted:

`https://httpbin.org/anything`

The script demonstrated:

- Sequential HTTP requests.
- Concurrent HTTP requests.
- Python `ThreadPoolExecutor`.
- Local counter simulation.
- Counter behavior with and without `threading.Lock`.

The purpose was to understand concurrency and race-condition concepts.

This script was not a Wolt test.

It does not demonstrate a race condition in Wolt's application.

---

## 12. Research Limitations

Several limitations remained at the end of the investigation:

1. Backend implementation was not directly inspected.
2. The exact response for every boundary input was not preserved.
3. The exact remembered cart quantity cap was not verified.
4. The original complete `OVERFLOW.PY` script was unavailable.
5. Dynamic testing of the New Cart API was incomplete.
6. No backend integer width was identified.
7. No server-side arithmetic overflow was demonstrated.
8. No price manipulation or payment impact was demonstrated.
9. Frontend observations could not independently establish backend trust or validation behavior.

These limitations are part of the research results.

They should not be interpreted as proof that a vulnerability exists.

---

## 13. Final Research Assessment

### Confirmed Frontend Observations

- Legacy Basket route references.
- Frontend numeric fields.
- Frontend arithmetic operations.
- Checkout payload construction.
- Quantity-clamping logic.
- BigDecimal-like serialization.
- New Cart API route references.
- Cart coordinator architecture.
- JavaScript module extraction and comparison.

### Partially Supported or Recalled Observations

- Negative quantity rejection.
- Approximate cart quantity cap.
- Some backend technology indicators.

### Unresolved Questions

- Backend quantity validation.
- Backend price recalculation.
- Backend numeric data types.
- Server-side arithmetic boundaries.
- Whether any frontend restriction can be bypassed through an authorized request path.
- Whether frontend precision behavior can affect a real server-side outcome.

### Final Result

The research successfully mapped several frontend numeric-processing paths and cart-related architectural components.

However, no integer overflow, price manipulation, authorization bypass, or other exploitable security vulnerability was confirmed.

**Final Status: Research and architecture mapping completed. No vulnerability claim.**

---

## 14. Next Research Direction

Future research should prioritize obtaining reproducible evidence for the unresolved backend questions rather than continuing to infer backend behavior from frontend code.

Potential next steps include:

- Reviewing exact request and response records.
- Mapping server-side validation behavior through authorized testing.
- Separating client-side restrictions from backend enforcement.
- Investigating arithmetic behavior only where a valid and authorized request path exists.
- Preserving reproducible evidence for every security claim.

The research should remain within the applicable security testing scope.

---

**End of Research Log**
