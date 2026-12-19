# Scripts and Research Methodology

## 1. Overview

This document describes the scripts, tools, and methodologies used during the Wolt numeric-handling research.

The scripts served different purposes:

1. Inspecting frontend JavaScript bundles.
2. Extracting specific JavaScript modules.
3. Observing API request behavior.
4. Understanding sequential and concurrent request execution.
5. Studying numeric handling and validation concepts.

Not every script was designed to test Wolt directly.

---

## 2. JavaScript Module Extraction

### Script: `module_extractor.py`

This script was used to locate and extract a specific module from a downloaded JavaScript bundle.

The research focused on:

- Identifying module IDs.
- Locating module source code.
- Extracting relevant module content.
- Saving extracted code for manual inspection.

The extraction process was useful for examining modules such as:

| Module | Research Purpose |
|---|---|
| `627043` | Pricing arithmetic |
| `789115` | Checkout payload construction |
| `549183` | Numeric serialization |
| `345084` | Cart coordination |

The original bundle used during part of the investigation was:

`wolt-30860.js`

Its size was approximately 3 MB.

Repeated extraction results were compared using `cmp` to check whether the output was identical.

---

## 3. Wolt API Testing Script

### Script: `OVERFLOW.PY`

A Python script using HTTPX was prepared for observing Legacy Basket API behavior.

The script focused on the following endpoint:

`POST /order-xp/v1/baskets`

The research involved constructing requests with different quantity values and observing API responses.

The visible script material included:

- HTTPX request handling.
- A Legacy Basket request payload.
- A `count` field.
- `ThreadPoolExecutor`.
- Concurrent request execution with five workers.

Some script fragments also referred to a larger request loop.

However, the complete original script and its execution output were not preserved in the available documentation.

Therefore, this research does not claim that a complete 320-request incrementing test was successfully executed.

### Important Security Note

The original pasted script contained sensitive authentication-related material, including bearer tokens, cookies, and session-related values.

These values must never be included in a public repository.

Any exposed credentials should be invalidated or rotated.

---

## 4. Sequential and Concurrent Request Exercise

### Script: `OVERFLOW2.PY`

This was a separate educational exercise.

Unlike `OVERFLOW.PY`, it targeted:

`https://httpbin.org/anything`

The purpose was to understand the difference between sequential and concurrent request execution.

The script demonstrated:

- Sequential HTTP requests.
- Concurrent HTTP requests.
- Python `ThreadPoolExecutor`.
- A local counter simulation.
- Counter updates without a lock.
- Counter updates using `threading.Lock`.

This exercise was not a Wolt security test.

It did not demonstrate a Wolt race condition or an exploitable application vulnerability.

---

## 5. Tools Used

| Tool | Purpose |
|---|---|
| Python | Scripting and automation |
| HTTPX | HTTP request handling |
| ThreadPoolExecutor | Concurrent task execution |
| threading.Lock | Demonstrating synchronized counter updates |
| JavaScript bundle analysis | Frontend reconnaissance |
| `module_extractor.py` | Extracting JavaScript modules |
| `cmp` | Comparing extracted files |
| Burp Suite Community | HTTP traffic inspection |
| Kali Linux WSL | Research environment |

---

## 6. Research Methodology

The research followed a sequence of observation, analysis, and documentation.

### Phase 1: Reconnaissance

- Identify publicly accessible application resources.
- Inspect frontend JavaScript bundles.
- Identify relevant API routes.
- Record observable technology indicators.

### Phase 2: Static Analysis

- Locate relevant JavaScript modules.
- Extract module source code.
- Review arithmetic operations.
- Identify numeric serialization and conversion.
- Trace cart-related data structures.

### Phase 3: Input Validation Research

- Consider negative values.
- Consider zero and decimal values.
- Consider larger numeric values.
- Consider unexpected input types.
- Record observable responses.

### Phase 4: Architecture Analysis

- Identify Legacy Basket routes.
- Identify New Cart routes.
- Trace frontend cart service methods.
- Review cart coordination logic.
- Document testing limitations.

### Phase 5: Documentation

- Separate confirmed observations from hypotheses.
- Record incomplete test results honestly.
- Avoid claiming vulnerabilities without reproducible evidence.
- Document scripts and their intended purposes.

---

## 7. Evidence and Reproducibility

Research conclusions should be supported by available evidence.

Useful evidence includes:

- Original JavaScript bundle files.
- Extracted module files.
- API request and response records.
- Script source code.
- Terminal output.
- Reproducible observations.

Where original evidence is incomplete, the documentation explicitly identifies the limitation.

A theoretical numeric boundary or frontend implementation detail is not sufficient to establish a backend vulnerability.

---

## 8. Safety and Scope

Testing should remain within authorized security research scope.

Scripts must not contain:

- Bearer tokens.
- Session cookies.
- Personal authentication data.
- Private account identifiers.
- Other secrets.

Public documentation should contain sanitized examples only.

Concurrency exercises against public testing services should not be presented as evidence of behavior in the Wolt application.

---

## 9. Conclusion

The research used Python automation, HTTPX, JavaScript module extraction, and manual frontend analysis.

The scripts supported different research activities, from API observation to educational concurrency experiments.

The most important methodological principle was to distinguish between:

- Directly observed behavior.
- Static frontend implementation.
- Theoretical security implications.
- Unverified backend assumptions.

This distinction keeps the research technically accurate and reproducible.
