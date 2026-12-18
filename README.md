# Wolt Integer Handling Research

**A 21-Day Security Research Project**

Research into numeric handling, quantity serialization, cart architecture, and potential business logic weaknesses in Wolt's web application.

---

## 1. Overview

This project documents a 21-day security research investigation into how Wolt's cart systems handle numeric values, quantities, and item data.

The research focused on understanding frontend implementation, API request structures, numeric serialization, and potential inconsistencies between client-side calculations and server-side validation.

The investigation covered two cart architectures:

- Legacy Basket (`/order-xp/v1/baskets`)
- New Cart (`/cx/v1/carts`)

The primary research question was:

**Can inconsistencies in numeric representation, quantity validation, or data processing lead to unexpected cart behavior or business logic vulnerabilities?**

---

## 2. Research Objectives

- Analyze numeric handling in cart operations.
- Understand quantity serialization and deserialization.
- Investigate JavaScript Number precision limitations.
- Identify frontend quantity validation mechanisms.
- Examine API request and response structures.
- Understand the relationship between frontend validation and backend processing.
- Identify potential integer overflow and precision-loss scenarios.

---

## 3. Research Scope

### 3.1 Legacy Basket

Endpoint investigated:

`POST /order-xp/v1/baskets`

Research activities:

- Examined basket request structures.
- Investigated the numeric `count` field.
- Analyzed item quantity handling.
- Performed manual testing of numeric behavior.

### 3.2 New Cart Architecture

Relevant API endpoints identified:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/cx/v1/carts/items` | Add items |
| PATCH | `/cx/v1/carts/{cartPdrn}/items` | Update cart items |
| GET | `/cx/v1/carts/by-id/{cartPdrn}` | Retrieve cart |

Frontend investigation covered:

- Cart coordinator.
- Queue management.
- Add-item request flow.
- Cart identity handling.
- Quantity serialization.

### 3.3 Numeric Serialization

A frontend BigDecimal conversion implementation was identified.

Observed behavior:

- Numeric values are rounded to six decimal places.
- Values are converted into string representations.
- Decimal precision is stored separately through `decimal_places`.
- JavaScript Number is used before BigInt conversion.

This raised a research question about potential precision loss when handling sufficiently large numeric values.

These observations concern frontend code and do not establish backend vulnerability.

---

## 4. Technical Observations

### BigDecimal Representation

The frontend represents decimal values using:

```json
{
  "value": "1570",
  "decimal_places": 2
}
```

This representation separates the numeric value from its decimal precision.

### Quantity Processing

The research identified frontend logic related to:

- Quantity encoding.
- Quantity decoding.
- Maximum purchase quantity.
- Remaining quantity.
- Cart item updates.

### Cart Coordinator

Module `345084` was extracted for static analysis.

The investigation identified:

- Queue-based cart operations.
- `enqueueAdd()`.
- Cart identity construction.
- Add-item request coordination.

---

## 5. Tools and Environment

| Tool | Purpose |
|---|---|
| Kali Linux | Research environment |
| Python | Static analysis automation |
| JavaScript bundle analysis | Frontend investigation |
| grep | Searching bundle contents |
| Burp Suite Community | HTTP request inspection |
| Git | Version control |
| GitHub | Research documentation |

---

## 6. Scripts

### module_extractor.py

Python utility used to extract individual JavaScript modules from a bundled application file.

The extracted modules can then be examined independently during static analysis.

---

## 7. Testing Status

| Research Area | Status |
|---|---|
| Legacy Basket numeric handling | Manually tested |
| New Cart API architecture | Investigated |
| BigDecimal serialization | Frontend implementation analyzed |
| Cart Coordinator | Static analysis completed |
| New Cart backend validation | Not fully verified |
| Server-side integer overflow | Not confirmed |
| Security impact | Not established |

---

## 8. Limitations

- Backend implementation was not directly inspected.
- Frontend observations cannot independently establish server-side behavior.
- New Cart dynamic testing was limited by the absence of a valid cart identifier and corresponding request context.
- No confirmed security impact was established.

---

## 9. Conclusion

This 21-day investigation provided practical experience in:

- JavaScript bundle analysis.
- API architecture investigation.
- Numeric representation and serialization.
- Cart business logic analysis.
- Manual security testing.
- Python-based static analysis.

The research produced technical observations and potential areas for further investigation.

**No vulnerability is claimed or confirmed by this research.**

---

## Disclaimer

This repository documents independent security research for educational and defensive purposes.

All testing should be conducted within authorized scope and in accordance with the relevant security testing policy.
