# GreystoneCodingChallenge


A FastAPI-based RESTful API for managing users and loans with a SQLite database backend.

---

## 🚀 Setup Instructions

1. **Create a Python virtual environment** using the `requirements.txt` file:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or `venv\Scripts\activate` on Windows
   pip install -r requirements.txt

2. **Update config file**
    Open GreystoneCodingChallenge/config.ini and set the full absolute path for database.engine_path. It should point to your SQLite .db file:
   ```
    [database]
    engine_path = sqlite:///D:/__Projects/GreystoneCodingChallenge/database/greystone.db

3. **Activate Virtual Environemnt (if not already activated)**
   and then cd to the app home 
   ```
    cd GreystoneCodingChallenge/app/

4. **Run the FastAPI server**
    ``` bash
    fastapi run main.py

5. API will then be live at http://0.0.0.0:8000


# 📡 Valid API Endpoints

## Create a User

### POST /user/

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

### POST /loan/

create a new loan

    ``` json
    {
        "username": "snoopSnoop",
        "amount": 1200,
        "annual_interest_rate": 0.20,
        "loan_term_in_months": 3
    }

## Get Loan schedule

### GET /loan/{loan_id}/schedule

Returns full amortization schedule for a loan 

## Get loan summary for a month

### GET /loan/{loan_id}/summary/{month integer}

Fetch loan summary for a specific month (e.g., 1, 2, 3, ...)

## Get loan under a user

### GET /user/{username}/loans

Returns all loans owned by a user

## Share loan with another user

### POST /loan/{loan_id}/share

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
