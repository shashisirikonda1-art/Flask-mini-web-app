# -*- coding: utf-8 -*-
"""
========================================================
  Task 3 – Flask Mini Web App
  Project : Task Manager Web Application
  Author  : SHASHI
  Date    : 2026
  Version : 1.0.0

  Description:
    A Flask-based mini web application that allows users
    to add, view, complete, and delete tasks. Tasks are
    stored persistently in a JSON file. The app features
    a responsive, dark-themed UI with smooth animations.
========================================================
"""

# ─────────────────────────────────────────────────────────
# IMPORTS
# ─────────────────────────────────────────────────────────
from flask import Flask, render_template, request, redirect, url_for, flash
import json          # For reading/writing tasks to a JSON file
import os            # For file path operations
import logging       # For logging requests and errors
from datetime import datetime  # For timestamping tasks

# ─────────────────────────────────────────────────────────
# FLASK APP INITIALIZATION
# ─────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = "flask_mini_webapp_secret_2026"   # Required for flash messages

# ─────────────────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────────────────
DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "tasks.json")
LOG_FILE  = os.path.join(os.path.dirname(__file__), "logs", "app.log")

# Ensure data and logs directories exist
os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
os.makedirs(os.path.dirname(LOG_FILE),  exist_ok=True)

# ─────────────────────────────────────────────────────────
# LOGGING SETUP
# ─────────────────────────────────────────────────────────
logging.basicConfig(
    filename=LOG_FILE,
    filemode="a",
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════════════
#  DATA HELPER FUNCTIONS  –  Read and write tasks.json
# ═══════════════════════════════════════════════════════════

def load_tasks() -> list:
    """
    Load tasks from the JSON data file.

    Returns:
        list: A list of task dictionaries.
              Returns an empty list if the file doesn't exist.
    """
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        logger.error(f"Error loading tasks: {e}")
        return []


def save_tasks(tasks: list):
    """
    Save the tasks list to the JSON data file.

    Args:
        tasks (list): The list of task dictionaries to persist.
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, indent=4, ensure_ascii=False)
        logger.info(f"Tasks saved successfully. Total: {len(tasks)}")
    except IOError as e:
        logger.error(f"Error saving tasks: {e}")


def get_next_id(tasks: list) -> int:
    """
    Generate the next unique task ID.

    Args:
        tasks (list): Current list of tasks.

    Returns:
        int: Next available ID (max existing ID + 1, or 1 if empty).
    """
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


# ═══════════════════════════════════════════════════════════
#  ROUTES  –  URL endpoints for the Flask app
# ═══════════════════════════════════════════════════════════

@app.route("/")
def index():
    """
    Home page – displays all tasks with stats.
    GET /
    """
    tasks = load_tasks()

    # Calculate statistics for the dashboard
    total     = len(tasks)
    completed = sum(1 for t in tasks if t["status"] == "completed")
    pending   = sum(1 for t in tasks if t["status"] == "pending")

    logger.info(f"Index page loaded. Total tasks: {total}")
    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed,
        pending=pending
    )


@app.route("/add", methods=["GET", "POST"])
def add_task():
    """
    Add a new task.
    GET  /add  – Show the add-task form.
    POST /add  – Process the submitted form data.
    """
    if request.method == "POST":
        # ── Extract form fields ──
        title    = request.form.get("title", "").strip()
        desc     = request.form.get("description", "").strip()
        priority = request.form.get("priority", "medium")
        category = request.form.get("category", "General").strip()

        # ── Validate: title is required ──
        if not title:
            flash("⚠️  Task title is required!", "error")
            logger.warning("Add task failed – empty title submitted.")
            return redirect(url_for("add_task"))

        # ── Build the new task dict ──
        tasks   = load_tasks()
        new_task = {
            "id"         : get_next_id(tasks),
            "title"      : title,
            "description": desc,
            "priority"   : priority,
            "category"   : category,
            "status"     : "pending",
            "created_at" : datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        tasks.append(new_task)
        save_tasks(tasks)

        flash(f"✅  Task '{title}' added successfully!", "success")
        logger.info(f"New task added: ID={new_task['id']}, Title='{title}'")
        return redirect(url_for("index"))

    # GET request – render the form
    return render_template("add_task.html")


@app.route("/complete/<int:task_id>")
def complete_task(task_id: int):
    """
    Mark a task as completed.
    GET /complete/<task_id>
    """
    tasks = load_tasks()
    found = False

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            task["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            found = True
            flash(f"✅  Task '{task['title']}' marked as completed!", "success")
            logger.info(f"Task completed: ID={task_id}, Title='{task['title']}'")
            break

    if not found:
        flash("❌  Task not found!", "error")
        logger.warning(f"Complete failed – Task ID {task_id} not found.")

    save_tasks(tasks)
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id: int):
    """
    Delete a task by its ID.
    GET /delete/<task_id>
    """
    tasks     = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(new_tasks) == len(tasks):
        flash("❌  Task not found!", "error")
        logger.warning(f"Delete failed – Task ID {task_id} not found.")
    else:
        flash("🗑️  Task deleted successfully!", "info")
        logger.info(f"Task deleted: ID={task_id}")

    save_tasks(new_tasks)
    return redirect(url_for("index"))


@app.route("/about")
def about():
    """
    About page – project information.
    GET /about
    """
    logger.info("About page visited.")
    return render_template("about.html")


# ─────────────────────────────────────────────────────────
# ERROR HANDLERS
# ─────────────────────────────────────────────────────────

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 – Page Not Found errors."""
    logger.warning(f"404 error: {request.url}")
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_error(e):
    """Handle 500 – Internal Server errors."""
    logger.error(f"500 error: {e}")
    return render_template("500.html"), 500


# ─────────────────────────────────────────────────────────
# RUN THE APPLICATION
# ─────────────────────────────────────────────────────────
if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    logger.info("Flask Mini Web App started.")
    print("\n  [*] Flask Mini Web App running!")
    print("  [>] Open your browser: http://127.0.0.1:5000\n")
    app.run(debug=True, host="0.0.0.0", port=5000)
