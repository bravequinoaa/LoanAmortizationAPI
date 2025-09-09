# Loan Amortization API


A FastAPI-based RESTful API for managing users and loans with a SQLite database backend.

---

## 🚀 Setup Instructions

1. **Create a Python virtual environment** using the `requirements.txt` file:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or `venv\Scripts\activate` on Windows
   pip install -r requirements.txt

2. **Add and Update .env**
    Create a .env file in the project home (LoanAmortizationAPI/.env) Open the .env file and add the variables for db_path and db_type. db_type sqllite and db_path should be the absolute path to the db script -- see below
   ```
    DB_TYPE=sqlite
    DB_PATH=/path/to/LoanAmortizationAPI/database/greystone.db

3. **Activate Virtual Environemnt (if not already activated) and then cd to the home path**
   ```
    cd LoanAmortizationAPI/

4. **Run the FastAPI server from home path**
    ```
    fastapi run app/main.py

5. API will then be live at http://0.0.0.0:8000


# 📡 Valid API Endpoints

## Create a User

### POST /users/

Create a new user

    ``` json
    {
        "username": "SnoopSnoop",
        "firstname": "Snoopy",
        "lastname": "Vano",
        "phone": "WOOOOOOOOF",
        "address": "200 Barktown",
        "email": "snoopy@bark.woof"
    }

## Create a loan

### POST /loans/

create a new loan

    ``` json
    {
        "username": "snoopSnoop",
        "amount": 1200,
        "annual_interest_rate": 0.20,
        "loan_term_in_months": 3
    }

## Get Loan schedule

### GET /loans/{loan_id}/schedule

Returns full amortization schedule for a loan 

## Get loan summary for a month

### GET /loans/{loan_id}/summary/{month integer}

Fetch loan summary for a specific month (e.g., 1, 2, 3, ...)

## Get loan under a user

### GET /users/{username}/loans

Returns all loans owned by a user

## Share loan with another user

### POST /loans/{loan_id}/share

share an existing loan with another user

Requests body example:

    ``` json
    {
        "shared_with_username": "SnoopSnoop"
    }


## 🧠 Project Structure & Approach

This project is built using **FastAPI** for high performance and automatic OpenAPI documentation.

### 📁 API Structure

APIs are organized using **routers**, split by function:
- `user` endpoints
- `loan` endpoints

### 🗃️ Database

- **SQLite** is used as the database.
- Interactions are handled using **SQLAlchemy ORM**.
- Database models are defined in `app/models/`, including:
  - `User`
  - `Loan`
  - `LoanShare` (for many-to-many relationships between loans and users)

### 🧾 Schemas

- Request and response data are validated using **Pydantic schemas** in `app/schemas/`.

### ⚙️ CRUD Abstraction

- Business logic and database operations are separated from API routes using a **CRUD layer** in `app/crud/`.

### ✅ Design Principles

- The architecture follows **RESTful design principles**.
- Routes, models, schemas, and DB logic are kept **modular and decoupled** for maintainability and clarity.

## TODO:
- Add testing for apis and db