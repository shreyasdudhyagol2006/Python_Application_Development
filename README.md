# Python Application Development

## Project: Task Management REST API

### Description
This project is a Task Management REST API developed using Python and Flask. It allows users to create, view, update and delete tasks.

### Technologies Used
- Python
- Flask
- SQLite
- REST API
- Requests

### Features
1. Create new tasks.
2. View all tasks.
3. View and update individual tasks.
4. Delete tasks.
5. API key authentication.
6. Input validation.
7. Automated testing.

### Project Structure
- `app.py` – Main Flask application and API routes.
- `auth.py` – API authentication.
- `database.py` – SQLite database operations.
- `tests/` – Automated test cases.
- `test_requests.py` – API testing using Python Requests.
- `requirements.txt` – Project dependencies.

### Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python app.py
```

### Run API Tests

Keep the Flask server running and open another terminal:

```bash
python test_requests.py
```

### Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/tasks` | Create a task |
| GET | `/tasks` | View all tasks |
| GET | `/tasks/<id>` | View one task |
| PUT | `/tasks/<id>` | Update a task |
| DELETE | `/tasks/<id>` | Delete a task |

### Authentication

Protected API requests require this header:

`X-API-Key: mysecret123`

### Database

SQLite is used to store task information, including task ID, title, description and completion status.

### Conclusion

This project demonstrates Flask application development, database integration, CRUD operations, API authentication, input validation and API testing.