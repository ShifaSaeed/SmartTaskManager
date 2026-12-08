
import os
import json
import redis
import psycopg

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# PostgreSQL Database Connection
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://smarttaskuser:smarttaskpass@localhost:5432/smarttaskdb"
)

# Redis Cache Connection
REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://localhost:6379/0"
)

redis_client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=True
)

# Connect to PostgreSQL
def get_db_connection():
    return psycopg.connect(DATABASE_URL)


# Home Route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Smart Task Manager API is running!",
        "status": "success"
    })


# Get All Tasks (Redis + PostgreSQL)
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    try:
        # Check Redis cache first
        cached_tasks = redis_client.get("tasks")

        if cached_tasks:
            print("CACHE HIT: Data fetched from Redis")
            return jsonify(json.loads(cached_tasks)), 200

        # If cache is empty, fetch from PostgreSQL
        print("CACHE MISS: Fetching data from PostgreSQL")

        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, title, completed FROM tasks ORDER BY id"
                )
                rows = cur.fetchall()

        tasks = [
            {
                "id": row[0],
                "title": row[1],
                "completed": row[2]
            }
            for row in rows
        ]

        # Store fetched tasks in Redis for 5 minutes
        redis_client.setex(
            "tasks",
            300,
            json.dumps(tasks)
        )

        print("Tasks successfully stored in Redis cache")

        return jsonify(tasks), 200

    except Exception as error:
        print("Database/Redis error:", error)
        return jsonify({
            "error": "Could not fetch tasks"
        }), 500


# Add New Task
@app.route("/api/tasks", methods=["POST"])
def add_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()

    if not title:
        return jsonify({
            "error": "Task title is required"
        }), 400

    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO tasks (title)
                    VALUES (%s)
                    RETURNING id, title, completed
                    """,
                    (title,)
                )
                row = cur.fetchone()

        task = {
            "id": row[0],
            "title": row[1],
            "completed": row[2]
        }

        # Clear old cache after adding a task
        redis_client.delete("tasks")

        print("Task added and Redis cache cleared")

        return jsonify(task), 201

    except Exception as error:
        print("Database error:", error)
        return jsonify({
            "error": "Could not add task"
        }), 500


# Delete Task
@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM tasks WHERE id = %s RETURNING id",
                    (task_id,)
                )
                deleted = cur.fetchone()

        if deleted:
            # Clear old cache after deleting a task
            redis_client.delete("tasks")

            print("Task deleted and Redis cache cleared")

            return jsonify({
                "message": "Task deleted successfully"
            }), 200

        return jsonify({
            "error": "Task not found"
        }), 404

    except Exception as error:
        print("Database error:", error)
        return jsonify({
            "error": "Could not delete task"
        }), 500


# Run Flask Application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
