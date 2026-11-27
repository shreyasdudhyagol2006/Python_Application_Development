
import requests

BASE_URL = "http://127.0.0.1:5000"
HEADERS = {"X-API-Key": "mysecret123"}

# POST - Create Task
response = requests.post(
    BASE_URL + "/tasks",
    json={
        "title": "Learn Python",
        "description": "Complete Flask project"
    },
    headers=HEADERS
)

print("\nPOST - CREATE TASK")
print(response.status_code)
print(response.json())

task_id = response.json()["id"]

# GET - Read Tasks
response = requests.get(
    BASE_URL + "/tasks",
    headers=HEADERS
)

print("\nGET - READ TASKS")
print(response.status_code)
print(response.json())

# PUT - Update Task
response = requests.put(
    BASE_URL + f"/tasks/{task_id}",
    json={
        "title": "Learn Flask",
        "completed": True
    },
    headers=HEADERS
)

print("\nPUT - UPDATE TASK")
print(response.status_code)
print(response.json())

# DELETE - Delete Task
response = requests.delete(
    BASE_URL + f"/tasks/{task_id}",
    headers=HEADERS
)

print("\nDELETE - DELETE TASK")
print(response.status_code)
print(response.json())
