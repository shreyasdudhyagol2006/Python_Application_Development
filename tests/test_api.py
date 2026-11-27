
import os
import tempfile
import unittest

from app import create_app


class TaskAPITest(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        database_path = os.path.join(
            self.temp_dir.name, "test.db"
        )

        app = create_app({
            "TESTING": True,
            "DATABASE": database_path
        })

        self.client = app.test_client()

        self.headers = {
            "X-API-Key": "mysecret123"
        }

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_authentication(self):
        response = self.client.get("/tasks")
        self.assertEqual(response.status_code, 401)

    def test_create_task(self):
        response = self.client.post(
            "/tasks",
            json={"title": "Learn Python"},
            headers=self.headers
        )
        self.assertEqual(response.status_code, 201)

    def test_get_tasks(self):
        self.client.post(
            "/tasks",
            json={"title": "Learn Flask"},
            headers=self.headers
        )

        response = self.client.get(
            "/tasks", headers=self.headers
        )

        self.assertEqual(response.status_code, 200)

    def test_update_task(self):
        response = self.client.post(
            "/tasks",
            json={"title": "Learn Python"},
            headers=self.headers
        )

        task_id = response.get_json()["id"]

        response = self.client.put(
            f"/tasks/{task_id}",
            json={"title": "Learn Flask"},
            headers=self.headers
        )

        self.assertEqual(response.status_code, 200)

    def test_delete_task(self):
        response = self.client.post(
            "/tasks",
            json={"title": "Learn Python"},
            headers=self.headers
        )

        task_id = response.get_json()["id"]

        response = self.client.delete(
            f"/tasks/{task_id}",
            headers=self.headers
        )

        self.assertEqual(response.status_code, 200)


    def test_invalid_api_key(self):
        response = self.client.get(
            "/tasks",
            headers={"X-API-Key": "wrongkey"}
        )
        self.assertEqual(response.status_code, 401)

    def test_missing_title(self):
        response = self.client.post(
            "/tasks",
            json={"description": "No title"},
            headers=self.headers
        )
        self.assertEqual(response.status_code, 400)

    def test_invalid_json(self):
        response = self.client.post(
            "/tasks",
            data="invalid data",
            content_type="application/json",
            headers=self.headers
        )
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
