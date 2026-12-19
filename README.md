# Wolt Numeric Handling and Cart Architecture Research

**A 21-Day Security Research Project | December 2026**

## Overview

This repository documents an independent security research investigation into numeric handling, quantity validation, frontend arithmetic, cart architecture, and checkout payload construction in the Wolt Consumer web application.

The research began with a hypothesis about potential integer overflow in cart quantity handling. It later expanded into frontend numeric representation, price calculations, quantity constraints, and the architecture of the newer Cart API.

> **Research status:** No integer overflow, price manipulation, authorization bypass, or other security vulnerability has been confirmed. This repository documents technical observations, hypotheses, testing methodology, and research limitations.

## Research Questions

1. How are item quantities and prices represented in the frontend?
2. Where does the frontend calculate item totals and checkout amounts?
3. What client-side quantity constraints are implemented?
4. How do the Legacy Basket and New Cart architectures differ?
5. How are decimal values serialized and deserialized?
6. Does available evidence establish whether the backend independently validates quantities and recalculates prices?

## Main Technical Observations

### 1. Legacy Basket API

Endpoint investigated:

`POST /order-xp/v1/baskets`

The frontend schema contained numeric fields including:

- `count`
- `price`

Both were represented as JavaScript `number` values in the observed frontend schema.

Manual testing included different numeric and non-numeric input categories. A negative quantity was recalled as receiving a validation response equivalent to:

`Input should be greater than 0`

The exact response records for every tested input are not currently available.

### 2. Frontend Arithmetic

Static analysis identified frontend pricing operations in Webpack module `627043`.

Observed logic included:

- Per-unit price multiplied by quantity.
- A separate weighted-item calculation.
- Quantity and unit-weight conversion.
- Quantity aggregation.
- Rounding through `Math.round()`.

These findings describe frontend calculations and do not establish how the backend calculates or validates monetary values.

### 3. Checkout Payload Construction

Webpack module `789115` contained a checkout-related payload builder.

The investigated function was associated with constructing a `purchase_plan` using pricing and item information.

This was a static frontend observation. It does not demonstrate that client-supplied pricing is trusted by the backend.

### 4. Quantity Constraints

Frontend analysis identified quantity-clamping logic involving:

- `quantityLeft`
- `maxQuantityPerPurchase`

These values were used in a cart restore/reload-related flow.

A separate approximate cart quantity limit of 99–150 was recalled during manual testing, but the exact configured limit has not been independently verified.

### 5. BigDecimal Serialization

A newer cart-related frontend module contained a BigDecimal-like representation:

```json
{
  "value": "1570",
  "decimal_places": 2
}
```

The observed serialization path involved:

- Rounding to six decimal places.
- Conversion into an integer-like string.
- JavaScript `BigInt`.
- Separate decimal precision metadata.
- JavaScript `Number` in a decoding path.

This raised a potential frontend precision consideration, but no backend precision vulnerability was demonstrated.

### 6. New Cart Architecture

Frontend resources exposed routes including:

| Method | Endpoint |
|---|---|
| POST | `/cx/v1/carts/items` |
| PATCH | `/cx/v1/carts/{cartPdrn}/items` |
| GET | `/cx/v1/carts/by-id/{cartPdrn}` |

Static analysis also identified cart coordination logic in module `345084`, including queue-based operations and cart identity handling.

Dynamic testing remained incomplete because a valid `cart_pdrn` and corresponding request context were unavailable.

## Important Webpack Modules

| Module | Research observation |
|---|---|
| `627043` | Frontend price calculation and weighted-item arithmetic |
| `789115` | Checkout payload construction and `purchase_plan` |
| `345084` | Cart coordination and queue-based operations |
| `549183` | BigDecimal-like numeric serialization |

Module identifiers are specific to the analyzed frontend bundle and may change between deployments.

## Research Tools

- Kali Linux / WSL
- Python
- HTTPX
- JavaScript bundle analysis
- Python regular expressions
- grep
- wget
- Browser Developer Tools
- Burp Suite Community
- Git
- GitHub
- Wayback Machine

A Python utility named `module_extractor.py` was developed to extract individual Webpack modules from a downloaded JavaScript bundle.

## Research Documentation

| File | Description |
|---|---|
| `research/research-log.md` | Chronological research history |
| `research/legacy-basket-testing.md` | Legacy Basket investigation |
| `research/frontend-arithmetic.md` | Frontend numeric calculations |
| `research/validation-and-boundaries.md` | Input validation and numeric boundaries |
| `research/cart-architecture.md` | New Cart architecture |
| `research/backend-re
## Scope and Safety

Only test systems and accounts explicitly authorized by the applicable security program. Do not send extreme values, create orders, manipulate payments, or access other users' data unless the program rules explicitly permit the exact test.

Use controlled test accounts and non-production reproduction where possible.

Credentials, cookies, bearer tokens, session identifiers, personal data, and raw authenticated request dumps must never be committed.

Any credential previously exposed in a chat, terminal transcript, file, or repository should be treated as compromised and revoked or rotated.

## Evidence Language

This repository distinguishes:

- **Observed:** Directly visible in a source fragment, response, or test record.
- **Indicated:** Supported by context but not independently verified.
- **Hypothesis:** A question requiring further evidence.
- **Not established:** No reliable evidence currently demonstrates the claim.
