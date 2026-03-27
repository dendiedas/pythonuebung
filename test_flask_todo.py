import unittest
from flask_todo import app


class TestFlaskTodo(unittest.TestCase):

    def setUp(self):
        """Test-Client erstellen"""
        self.client = app.test_client()

    def test_add_task(self):
        """Test POST /tasks"""
        response = self.client.post(
            "/tasks",
            json={"title": "Test Aufgabe"}
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json["title"], "Test Aufgabe")

    def test_add_task_invalid(self):
        """Test ungültige Aufgabe"""
        response = self.client.post(
            "/tasks",
            json={}
        )

        self.assertEqual(response.status_code, 400)

    def test_get_tasks(self):
        """Test GET /tasks"""
        self.client.post(
            "/tasks",
            json={"title": "Task 1"}
        )

        response = self.client.get("/tasks")

        self.assertEqual(response.status_code, 200)
        self.assertTrue(len(response.json) > 0)

    def test_get_single_task(self):
        """Test GET /tasks/<id>"""
        post = self.client.post(
            "/tasks",
            json={"Task X"}
        )

        task_id = post.json["id"]

        response = self.client.get(f"/tasks/{task_id}")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["id"], task_id)

    def test_delete_task(self):
        """Test DELETE /tasks/<id>"""
        post = self.client.post(
            "/tasks",
            json={"title": "Task löschen"}
        )

        task_id = post.json["id"]

        response = self.client.delete(f"/tasks/{task_id}")

        self.assertEqual(response.status_code, 204)


if __name__ == "__main__":
    unittest.main()