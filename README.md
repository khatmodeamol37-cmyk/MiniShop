
# MiniShop — E-commerce Application

## 1. Project Overview

MiniShop is a beginner-friendly e-commerce application built to practice
Python backend development. It provides product management, user
authentication, shopping cart functionality, order management,
administration, and sales reporting.

## 2. Technologies Used

- **Python** — backend programming
- **FastAPI** — REST API development
- **SQLAlchemy** — database ORM
- **SQLite** — database storage
- **Pydantic** — request and response validation
- **JWT** — token-based authentication
- **HTML, CSS, JavaScript** — frontend
- **Django Admin** — administrative interface
- **Pandas** — sales report generation
- **pytest and HTTPX** — automated testing

## 3. Project Structure

```text
MiniShop/
├── backend/
│   ├── app/
│   ├── tests/
│   │   ├── test_cart.py
│   │   └── test_api.py
│   └── minishop.db
├── django_admin/
├── frontend/
├── reports/
│   ├── sales_report.py
│   └── sales_report.csv
└── README.md
```

## 4. Main Features

- Product CRUD operations
- User registration and login
- JWT-based authentication
- Shopping cart management
- Order creation and retrieval
- Product administration using Django Admin
- Sales reports using Pandas
- Automated tests using pytest

## 5. Run the FastAPI Backend

Open a terminal in the project root:

```bash
cd backend
```

Activate the virtual environment if it is not already active:

```bat
venv\Scripts\activate
```

Start FastAPI:

```bash
python -m uvicorn app.main:app --reload
```

API base URL:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

## 6. Run Django Admin

Open a separate terminal in the project root:

```bash
cd django_admin
```

Activate the backend virtual environment:

```bat
..\backend\venv\Scripts\activate
```

Start Django:

```bash
python manage.py runserver 8001
```

Django Admin:

http://127.0.0.1:8001/admin/

Django Admin uses the existing SQLite database for the mapped
business tables.

## 7. Run Automated Tests

From the project root, activate the virtual environment if needed,
then run:

```bash
python -m pytest backend/tests -v
```

The current test suite covers:
- Home endpoint response
- Product list response
- Existing product retrieval
- Missing product handling
- Cart total calculation

## 8. Generate the Sales Report

Run from the project root:

```bash
python reports/sales_report.py
```

The script reads order data from the SQLite database, calculates
sales information, and exports a CSV report.

Output:

`reports/sales_report.csv`

## 9. Database

The application uses SQLite.

Database file:

`backend/minishop.db`

FastAPI uses SQLAlchemy to interact with the database. Django Admin
maps selected existing tables to provide an administrative interface.

## 10. Future Improvements

- Add isolated test database fixtures
- Add more authentication and cart tests
- Add order and checkout validation
- Add pagination and filtering
- Add logging and structured error handling
- Add Docker and CI/CD
- Deploy the application to a cloud platform

## 11. Learning Outcomes

This project provided practice with:
- Building REST APIs with FastAPI
- Database operations with SQLAlchemy
- Authentication and dependency injection
- Testing APIs using pytest and TestClient
- Integrating Django Admin with an existing database
- Creating sales reports with Pandas
