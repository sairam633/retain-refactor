# CHANGES.md

## Overview

This document outlines the key changes made while refactoring the legacy user management API as part of the Retain coding challenge.

---

## 🚨 Major Issues Identified

1. **SQL Injection Risks**: User inputs were directly interpolated into SQL strings.
2. **Plaintext Passwords**: Passwords were stored and compared in plaintext.
3. **Monolithic App Structure**: All logic was in a single `app.py` file.
4. **Improper API Responses**: Responses were raw strings, not JSON.
5. **Missing HTTP Status Codes**: Errors and responses all returned `200 OK`.
6. **No Input Validation**: No checks on inputs like email, name, etc.
7. **No Password Hashing**: A major security flaw in login and storage.

---

## ✅ Changes Made

### 1. **Code Organization**
- Created an `app/` package to separate routes, DB, and utility logic.
- Moved Flask app initialization to `__init__.py` using `create_app()`.
- Modularized routing, DB access, and utilities.

### 2. **Security Improvements**
- Used `sqlite3` parameterized queries to eliminate SQL injection.
- Added password hashing with `werkzeug.security`.
- Replaced direct password comparison with safe hash verification.

### 3. **Best Practices**
- Replaced string responses with proper `JSON` using `jsonify()`.
- Returned meaningful HTTP status codes (e.g., 200, 201, 400, 404).
- Added minimal input validation for POST/PUT requests.
- Encapsulated DB access using `get_db()`.

---

## ⚖️ Assumptions & Trade-offs

- Assumed SQLite would remain as the DB backend (no ORM used).
- Chose to avoid adding libraries like Marshmallow or Pydantic for input validation to stay within time constraints.
- Focused on backend only as instructed; no frontend/UI changes.

---

## 📈 What I'd Do with More Time

- Add unit tests using `pytest` or `unittest`.
- Implement input schema validation (e.g., email format).
- Introduce error logging with `logging` module.
- Use Flask Blueprints for scalable routing.
- Replace raw SQL with SQLAlchemy or Peewee ORM.

---

## 🤖 AI Usage Disclosure

- **Tool Used**: ChatGPT (OpenAI)
- **Used For**:
  - Guidance on structuring Flask applications
  - Rewriting insecure SQL queries
  - Suggesting security best practices
- **Code Review**: All AI suggestions were manually reviewed and adapted.

