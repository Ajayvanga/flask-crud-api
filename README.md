# Flask Task Manager API 📝

A RESTful CRUD API built with **Flask** and **SQLAlchemy** for Week 2 of the mini-project series.

---

## 🗂️ Project Structure

```
flask_crud_api/
├── app/
│   ├── __init__.py          # App factory
│   ├── models.py            # SQLAlchemy Task model
│   ├── routes/
│   │   └── tasks.py         # All CRUD endpoints
│   └── utils/
│       ├── error_handlers.py
│       └── validators.py
├── config.py                # Dev / Prod configs
├── run.py                   # Entry point
├── requirements.txt
└── postman_collection.json  # Import into Postman
```

---

## 🚀 Setup & Run

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd flask_crud_api

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the server
python run.py
# → Running on http://localhost:5000
```

---

## 📡 API Endpoints

Base URL: `http://localhost:5000/api/v1`

| Method   | Endpoint         | Description             |
|----------|------------------|-------------------------|
| `POST`   | `/tasks`         | Create a new task       |
| `GET`    | `/tasks`         | List all tasks          |
| `GET`    | `/tasks/:id`     | Get a single task       |
| `PUT`    | `/tasks/:id`     | Full update of a task   |
| `PATCH`  | `/tasks/:id`     | Partial update of task  |
| `DELETE` | `/tasks/:id`     | Delete a task           |

### Query Parameters (GET /tasks)

| Param      | Values                              | Description          |
|------------|-------------------------------------|----------------------|
| `status`   | `pending`, `in_progress`, `completed` | Filter by status   |
| `priority` | `low`, `medium`, `high`             | Filter by priority   |
| `page`     | integer (default: 1)                | Pagination           |
| `per_page` | integer (default: 10, max: 100)     | Items per page       |

---

## 📦 Request & Response Examples

### Create Task
```http
POST /api/v1/tasks
Content-Type: application/json

{
  "title": "Build REST API",
  "description": "Week 2 mini project",
  "status": "in_progress",
  "priority": "high"
}
```

```json
{
  "success": true,
  "data": {
    "id": 1,
    "title": "Build REST API",
    "description": "Week 2 mini project",
    "status": "in_progress",
    "priority": "high",
    "created_at": "2025-01-01T10:00:00",
    "updated_at": "2025-01-01T10:00:00"
  }
}
```

### Error Response
```json
{
  "success": false,
  "error": "'title' is required."
}
```

---

## 🧪 Testing with Postman

1. Open Postman → **Import** → select `postman_collection.json`
2. The collection includes a `base_url` variable set to `http://localhost:5000/api/v1`
3. Run requests in order: **Create → Read → Update → Delete**
4. Error-case requests are included at the bottom

---

## ✅ Task Fields

| Field         | Type   | Required | Values                                   |
|---------------|--------|----------|------------------------------------------|
| `title`       | string | ✅ Yes   | Max 120 characters                       |
| `description` | string | ❌ No    | Any text                                 |
| `status`      | string | ❌ No    | `pending`, `in_progress`, `completed`    |
| `priority`    | string | ❌ No    | `low`, `medium`, `high`                  |

---

## 🛡️ Error Handling

| Status | Meaning                  |
|--------|--------------------------|
| 400    | Bad request / invalid JSON |
| 404    | Resource not found       |
| 405    | Method not allowed       |
| 422    | Validation failed        |
| 500    | Internal server error    |

---

## 🔧 GitHub Setup

```bash
git init
git add .
git commit -m "feat: initial Flask CRUD API"
git remote add origin <your-repo-url>
git push -u origin main
```