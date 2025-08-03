# CHANGES.md

## Overview

This file documents the changes made in implementing the Task 2: URL Shortener Service.

---

## Issues Addressed

- No original code or structure was provided for Task 2.
- Built a full Flask app from scratch with modular design.

---

## Changes Made

### Core Features
- Implemented `/api/shorten` to shorten URLs using a random 6-character code.
- Implemented redirect handler `/<short_code>` to redirect to original URL.
- Implemented `/api/stats/<short_code>` to track creation time and click count.

### Utilities
- Added `utils.py` for short code generation and URL validation.
- Created `models.py` with a thread-safe `URLStore` using `threading.Lock`.

### App Structure
- Organized code into logical files: `main.py`, `models.py`, `utils.py`.
- Used Flask and Python’s standard library only (no DB or frameworks).

### Testing
- Added `tests/test_app.py` with 5 automated test cases using `pytest` and `requests`.

### Postman
- Provided a ready-to-use Postman collection for manual testing.

---

## Security & Validation
- Validates URL input using regex.
- Handles invalid JSON, missing fields, duplicate codes safely.

