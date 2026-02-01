# CRUD API with Flask

A simple RESTful API built with Flask to perform CRUD (Create, Read, Update, Delete) operations on a `users` resource. This API stores data in an in-memory dictionary and uses UUID for unique user IDs.

---

## Features

- Create a new user with `name`, `email`, and `age`.
- Retrieve all users or a specific user by ID.
- Update existing user data.
- Delete a user.
- Input validation (valid email, required fields).
- Proper HTTP status codes for responses:
  - 201 Created
  - 200 OK
  - 400 Bad Request
  - 404 Not Found

---

## User Model

| Field | Type | Description |
|-------|------|-------------|
| `id` | UUID | Unique user identifier |
| `name` | String | User's name |
| `email` | String | User's email (validated) |
| `age` | Integer | User's age |

---

## Requirements

- Python 3.x
- Flask

Install Flask:

```bash
pip install flask
