from flask import Flask, jsonify, render_template
from pathlib import Path
import pythonproject

app = Flask(__name__)

# Store tasks.csv beside this file.
DATA_FILE = Path(__file__).with_name("tasks.csv")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    tasks = pythonproject.load_tasks(str(DATA_FILE))

    # Convert Python's field names to the names used by the webpage.
    webpage_tasks = []
    for task in tasks:
        webpage_tasks.append({
            "id": task["task_id"],
            "name": task["name"],
            "subject": task["subject"],
            "taskType": task["task_type"],
            "deadline": task["deadline"],
            "importance": task["importance"],
            "difficulty": task["difficulty"],
            "hours": float(task["estimated_hours"]),
            "status": task["status"],
            "score": int(task["priority_score"]),
            "priority": task["priority"],
            "createdAt": 0
        })

    return jsonify(webpage_tasks)


if __name__ == "__main__":
    app.run(debug=True)