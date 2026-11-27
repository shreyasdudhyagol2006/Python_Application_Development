
import os
from flask import Flask, request, jsonify
from database import get_connection, init_db
from auth import require_api_key


def create_app(test_config=None):
    app = Flask(__name__)

    app.config["DATABASE"] = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "tasks.db"
    )

    if test_config:
        app.config.update(test_config)

    init_db(app.config["DATABASE"])

    # Home endpoint
    @app.route("/", methods=["GET"])
    def home():
        return jsonify({
            "message": "Task Management API is running"
        })

    # Create task
    @app.route("/tasks", methods=["POST"])
    @require_api_key
    def create_task():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Valid JSON required"}), 400

        title = data.get("title")
        description = data.get("description", "")

        if not isinstance(title, str) or not title.strip():
            return jsonify({"error": "Valid title required"}), 400

        if not isinstance(description, str):
            return jsonify({"error": "Invalid description"}), 400

        connection = get_connection(app.config["DATABASE"])

        cursor = connection.execute(
            "INSERT INTO tasks (title, description) VALUES (?, ?)",
            (title.strip(), description)
        )

        connection.commit()
        task_id = cursor.lastrowid
        connection.close()

        return jsonify({
            "id": task_id,
            "title": title.strip(),
            "description": description,
            "completed": False
        }), 201

    # Get all tasks
    @app.route("/tasks", methods=["GET"])
    @require_api_key
    def get_tasks():
        connection = get_connection(app.config["DATABASE"])

        tasks = connection.execute(
            "SELECT * FROM tasks"
        ).fetchall()

        connection.close()

        return jsonify([dict(task) for task in tasks])

    # Get one task
    @app.route("/tasks/<int:task_id>", methods=["GET"])
    @require_api_key
    def get_task(task_id):
        connection = get_connection(app.config["DATABASE"])

        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        connection.close()

        if task is None:
            return jsonify({"error": "Task not found"}), 404

        return jsonify(dict(task))

    # Update task
    @app.route("/tasks/<int:task_id>", methods=["PUT"])
    @require_api_key
    def update_task(task_id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Valid JSON required"}), 400

        connection = get_connection(app.config["DATABASE"])

        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        if task is None:
            connection.close()
            return jsonify({"error": "Task not found"}), 404

        title = task["title"]
        description = task["description"]
        completed = task["completed"]

        if "title" in data:
            if not isinstance(data["title"], str) or not data["title"].strip():
                connection.close()
                return jsonify({"error": "Invalid title"}), 400
            title = data["title"].strip()

        if "description" in data:
            if not isinstance(data["description"], str):
                connection.close()
                return jsonify({"error": "Invalid description"}), 400
            description = data["description"]

        if "completed" in data:
            if not isinstance(data["completed"], bool):
                connection.close()
                return jsonify({"error": "Completed must be true or false"}), 400
            completed = int(data["completed"])

        connection.execute(
            """UPDATE tasks
               SET title = ?, description = ?, completed = ?
               WHERE id = ?""",
            (title, description, completed, task_id)
        )

        connection.commit()

        updated_task = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        connection.close()

        return jsonify(dict(updated_task))

    # Delete task
    @app.route("/tasks/<int:task_id>", methods=["DELETE"])
    @require_api_key
    def delete_task(task_id):
        connection = get_connection(app.config["DATABASE"])

        task = connection.execute(
            "SELECT * FROM tasks WHERE id = ?",
            (task_id,)
        ).fetchone()

        if task is None:
            connection.close()
            return jsonify({"error": "Task not found"}), 404

        connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )

        connection.commit()
        connection.close()

        return jsonify({
            "message": "Task deleted successfully"
        })

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
