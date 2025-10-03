
---

# 📦 Inventory Management System API

A backend-heavy **FastAPI** project to track and manage products in a warehouse.
This API supports **CRUD operations**, stock management, and low-stock alerts.

---

## 🚀 Features

* **Product Management**

  * Create, Read, Update, Delete products
  * Each product has: `id`, `name`, `description`, `stock_quantity`, `low_stock_threshold`

* **Inventory Logic**

  * Stock quantity cannot go below **0**
  * Endpoints to **increase** and **decrease** stock
  * Prevents decreasing stock if not enough available

* **Bonus Features**

  * Low-stock endpoint → fetch all products below their threshold
  * Unit tests for stock operations

---

## 🛠 Tech Stack

* [FastAPI](https://fastapi.tiangolo.com/) – Web framework
* [SQLAlchemy](https://www.sqlalchemy.org/) – ORM
* [SQLite](https://www.sqlite.org/) – Default database (can switch to PostgreSQL/MySQL)
* [Pydantic](https://docs.pydantic.dev/) – Data validation
* [Uvicorn](https://www.uvicorn.org/) – ASGI server

---

## 📂 Project Structure

```
Inventary_Mangement_api/
│── main.py          # Entry point for FastAPI app
│── models.py        # SQLAlchemy models
│── schemas.py       # Pydantic schemas
│── crud.py          # CRUD operations
│── database.py      # Database connection/session
│── test_main.py     # Unit tests
│── requirements.txt # Dependencies
```

---

## ⚡ Installation & Setup

1️⃣ Clone the repo

```bash
git clone https://github.com/k-aniket-01/verto_task.git
cd inventory-api/Inventary_Mangement_api
```

2️⃣ Create a virtual environment & activate

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On Linux/Mac
source venv/bin/activate
```

3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

4️⃣ Run the server

```bash
uvicorn main:app --reload
```

Server runs on: **[http://127.0.0.1:8000](http://127.0.0.1:8000)**

---

## 📖 API Endpoints

### Products

| Method | Endpoint                 | Description          |
| ------ | ------------------------ | -------------------- |
| POST   | `/products/`             | Create a product     |
| GET    | `/products/`             | List all products    |
| GET    | `/products/{product_id}` | Get a single product |
| PUT    | `/products/{product_id}` | Update a product     |
| DELETE | `/products/{product_id}` | Delete a product     |

### Inventory

| Method | Endpoint                                | Description                      |
| ------ | --------------------------------------- | -------------------------------- |
| POST   | `/products/{product_id}/increase_stock` | Increase stock                   |
| POST   | `/products/{product_id}/decrease_stock` | Decrease stock (with validation) |
| GET    | `/products/low_stock`                   | List products below threshold    |

---

## 🧪 Running Tests

Run unit tests with:

```bash
pytest
```

---

## 📌 Example JSON (Create Product)

```json
{
  "name": "Laptop",
  "description": "Dell XPS 13",
  "stock_quantity": 10,
  "low_stock_threshold": 3
}
```

---

## 📚 API Docs

FastAPI provides interactive docs at:

* Swagger UI → [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* ReDoc → [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## ✅ Evaluation Criteria

* Proper CRUD operations
* Stock validation logic
* Error handling (400 Bad Request on invalid ops)
* Bonus: low-stock endpoint + test cases

---

