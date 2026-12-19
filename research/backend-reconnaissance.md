# Backend Technology Reconnaissance

## 1. Overview

This document records backend technology reconnaissance conducted during the Wolt numeric-handling research.

The objective was to identify publicly observable technology indicators and understand the possible backend components involved in request processing.

The investigation did not attempt to access private infrastructure or internal systems.

Technology fingerprints are treated as indicators rather than definitive proof of a complete backend architecture.

---

## 2. Observed Technology Indicators

During reconnaissance, several technologies and infrastructure components were considered.

| Technology | General Role | Research Context |
|---|---|---|
| Python | Programming language | Possible backend-related indicator |
| Uvicorn | ASGI server | Possible indication of a Python ASGI application |
| Kotlin | JVM programming language | Possible backend service technology |
| jOOQ | SQL and database query library | Possible database access layer |
| PostgreSQL | Relational database | Possible database technology |
| Kafka | Distributed event streaming platform | Possible messaging infrastructure |

The available research notes do not preserve enough endpoint-specific evidence to conclusively associate every technology with the tested cart or basket endpoints.

---

## 3. Technology Context

### 3.1 Python and Uvicorn

Python is a general-purpose programming language.

Uvicorn is an ASGI server commonly used to serve Python web applications.

The presence of Uvicorn-related indicators may suggest a Python-based application environment.

However, it does not prove that a particular API endpoint uses Python or that its numeric validation follows a specific framework.

### 3.2 Kotlin

Kotlin is a programming language that runs on the Java Virtual Machine and is commonly used for backend services.

Its presence as a technology indicator does not establish that the observed cart endpoints are implemented in Kotlin.

### 3.3 jOOQ

jOOQ is a library used to work with SQL databases through a Java-based programming interface.

It can provide an indication of database query infrastructure.

It does not reveal the exact database schema, numeric column types, or validation rules.

### 3.4 PostgreSQL

PostgreSQL is a relational database management system.

It supports several numeric data types, including integer and decimal types.

The research did not establish which PostgreSQL numeric types, if any, were used for Wolt cart quantities or prices.

### 3.5 Kafka

Kafka is a distributed event streaming platform.

It is commonly used for communication and event processing between services.

Its possible presence does not prove that cart updates or checkout operations use Kafka.

---

## 4. Relevance to Numeric Handling

Backend technology reconnaissance was relevant because numeric behavior can differ across application layers.

For example:

- JavaScript frontend calculations may use floating-point numbers.
- Backend services may use integer or decimal representations.
- Database columns may impose their own numeric limits.
- Different services may serialize and deserialize values differently.

These differences can create research opportunities involving precision, rounding, validation, and arithmetic consistency.

However, identifying a technology does not prove that a numeric vulnerability exists.

---

## 5. Research Limitations

The reconnaissance did not establish:

- The complete backend architecture.
- The implementation language of each tested endpoint.
- The exact database schema.
- The numeric data types used for cart fields.
- The arithmetic implementation used by backend services.
- The internal communication flow between services.

The available evidence was insufficient to make definitive claims about these implementation details.

---

## 6. Conclusion

The reconnaissance considered several backend technologies, including Python, Uvicorn, Kotlin, jOOQ, PostgreSQL, and Kafka.

These technologies provide useful context for understanding possible backend implementation patterns.

However, their exact relationship to the tested Wolt endpoints remained unverified.

The main conclusion is that frontend numeric behavior and backend numeric behavior must be investigated separately. Backend technology fingerprints alone cannot establish integer overflow, underflow, precision loss, or validation weaknesses.
