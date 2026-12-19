# Wolt New Cart Architecture Research

## 1. Overview

This document records the frontend architecture research conducted on Wolt's newer cart implementation.

The investigation focused on identifying cart-related API routes, frontend modules, cart identity handling, and request coordination.

The research was primarily based on static analysis of downloaded JavaScript bundles.

The purpose was to understand how cart operations are represented and coordinated before reaching backend APIs.

No confirmed security vulnerability was established.

---

## 2. New Cart API Routes

During frontend bundle analysis, the following routes were identified.

| HTTP Method | Route | Observed Purpose |
|---|---|---|
| POST | `/cx/v1/carts/items` | Add items to a cart |
| PATCH | `/cx/v1/carts/{cartPdrn}/items` | Update cart items |
| GET | `/cx/v1/carts/by-id/{cartPdrn}` | Retrieve a cart by identifier |

Other feed, item, and upsell-related routes were also encountered during bundle analysis.

This list is not an exhaustive inventory of the New Cart API.

The route observations came from frontend code and do not independently establish backend authorization or validation behavior.

---

## 3. Cart Service — Module 987379

Module `987379` contained an `addItems` method.

The method was observed calling:

`POST /cx/v1/carts/items`

This provided a useful reference for understanding how the frontend initiates cart item operations.

The module helped connect the frontend cart service layer with the observed New Cart API route.

---

## 4. Cart Coordinator — Module 345084

Module `345084` was identified as a cart coordinator component.

The analysis identified logic involving:

- `enqueueAdd()`
- `runAdd()`
- Request queue handling.
- Cart identity handling.
- Add-item coordination.

### 4.1 Request Coordination

The coordinator contained logic for managing add-item operations through a queue-like process.

This was relevant to understanding how multiple frontend cart operations may be coordinated.

However, the existence of queue logic does not prove that a race condition exists.

### 4.2 Cart Identity

The coordinator used a supplied cart identifier in the observed flow.

The investigation did not establish that this module independently generated a valid `cartPdrn`.

This became an important limitation when attempting to understand the dynamic New Cart request flow.

---

## 5. Cart Identifier: cart_pdrn

The New Cart architecture used a cart identifier referred to in the research as `cart_pdrn`.

The identifier was relevant because some observed routes required a cart identifier.

For example:

`GET /cx/v1/carts/by-id/{cartPdrn}`

and:

`PATCH /cx/v1/carts/{cartPdrn}/items`

The investigation did not obtain a valid identifier and matching request context needed to complete the intended dynamic testing.

Therefore, the New Cart investigation remained primarily static.

No conclusion about cart authorization, ownership enforcement, or identifier predictability was established.

---

## 6. Frontend Quantity Representation

The New Cart frontend analysis identified quantity-related structures.

The observed representation included fields such as:

- `quantity.value`
- `decimal_places`

This was relevant because the newer cart architecture appeared to use structured numeric representations rather than relying exclusively on simple integer values.

The frontend analysis also identified quantity-related logic involving:

- Quantity encoding.
- Quantity decoding.
- Maximum purchase quantity.
- Remaining quantity.
- Cart item updates.

These observations describe frontend implementation details and do not prove backend numeric behavior.

---

## 7. Bundle and Module Extraction

The investigation used the JavaScript bundle:

`wolt-30860.js`

The downloaded bundle was approximately 3 MB.

Module `345084` was extracted for closer inspection.

The extracted module was approximately 19 KB.

Repeated extraction results were compared using `cmp`.

The comparison produced no output, indicating that the compared files were byte-identical.

This helped verify that the extraction process produced consistent output for the same source bundle.

---

## 8. API Documentation Reconnaissance

The following documentation-related paths were checked during the investigation:

- `/openapi.json`
- `/docs`
- `/redoc`

They returned HTTP 404 in the tested context.

This does not establish that the entire service has no API documentation.

It only records the result for those tested paths.

---

## 9. Dynamic Testing Limitations

The investigation reached a point where further dynamic New Cart testing required a valid `cart_pdrn` and matching request context.

Without these, the intended request flow could not be reproduced reliably.

The research therefore shifted from active dynamic testing toward documentation and analysis of the evidence already collected.

No backend cart manipulation, unauthorized cart access, or exploitable numeric issue was confirmed.

---

## 10. Security-Relevant Research Questions

The architecture raised several potential research questions:

1. How does the backend validate cart identifiers?
2. How is cart ownership enforced?
3. Are item quantities validated independently by the backend?
4. Does the backend recalculate prices?
5. How are concurrent cart updates handled?
6. Are cart item updates atomic?
7. Does the backend enforce maximum purchase quantities?
8. Are decimal quantity values handled consistently across services?

These remain research questions, not confirmed weaknesses.

---

## 11. Conclusion

The New Cart investigation identified important frontend architecture components and API routes.

The most relevant observations were:

- `POST /cx/v1/carts/items`
- `PATCH /cx/v1/carts/{cartPdrn}/items`
- `GET /cx/v1/carts/by-id/{cartPdrn}`
- Module `987379` and its `addItems` method.
- Module `345084` and its cart coordination logic.
- The use of `cart_pdrn` in cart-related flows.
- Structured quantity representation.

The investigation provided a clearer understanding of the frontend cart architecture but did not establish a confirmed backend vulnerability.
