# ⚡ Task 3 – Flask Mini Web App: TaskFlow

> **A full-featured task manager web application built with Python Flask, Jinja2 templating, JSON storage, and a premium dark-themed UI — built for internship submission and GitHub portfolio.**

---

## 📌 Project Overview

**TaskFlow** is a Python Flask mini web application that demonstrates real-world web development skills. Users can create, complete, and delete tasks through a clean browser interface. All tasks are stored in a local JSON file, and every app event is logged to a log file.

---

## ✨ Features

| Feature | Description |
|---|---|
| ➕ Add Task | Create tasks with title, description, priority, and category |
| ✅ Complete Task | Mark any pending task as completed with one click |
| 🗑 Delete Task | Remove tasks with a confirmation prompt |
| 📊 Dashboard Stats | Live count of Total / Pending / Completed tasks |
| 🔥 Priority Levels | High 🔴 / Medium 🟡 / Low 🟢 colour-coded badges |
| 🗂 Categories | Assign custom categories to each task |
| 💾 JSON Storage | Tasks persist in `data/tasks.json` between sessions |
| 🪵 Logging | All events and errors logged to `logs/app.log` |
| ⚡ Flash Messages | Success / error / info notifications with auto-dismiss |
| 📱 Responsive UI | Dark glassmorphism design — works on all screen sizes |
| ❌ Error Pages | Custom 404 and 500 error pages |

---

## 🛠 Technologies Used

| Technology | Purpose |
|---|---|
| **Python 3** | Core programming language |
| **Flask 3.x** | Web framework (routes, templates, forms) |
| **Jinja2** | HTML templating engine (built into Flask) |
| **JSON** | Persistent task data storage |
| **Python logging** | Event and error logging to file |
| **HTML5 / CSS3** | Structure and dark glassmorphism styling |
| **Vanilla JavaScript** | Animations and interactivity |
| **Google Fonts (Inter)** | Modern typography |

---

## 📁 Project Structure

```
Task3_Flask_Mini_WebApp/
│
├── app.py                    ← Main Flask application (routes & logic)
├── requirements.txt          ← Python dependencies
├── README.md                 ← Project documentation
│
├── templates/                ← Jinja2 HTML templates
│   ├── base.html             ← Base layout (navbar, flash, footer)
│   ├── index.html            ← Dashboard with task list & stats
│   ├── add_task.html         ← Add new task form
│   ├── about.html            ← About / project info page
│   ├── 404.html              ← Custom 404 error page
│   └── 500.html              ← Custom 500 error page
│
├── static/                   ← Frontend assets
│   ├── css/
│   │   └── style.css         ← Full custom dark theme CSS
│   └── js/
│       └── main.js           ← Animations & interactivity
│
├── data/
│   └── tasks.json            ← Persistent task storage (auto-created)
│
└── logs/
    └── app.log               ← Application event logs (auto-created)
```

---

## ⚙️ How to Run

### Step 1 — Navigate to the project folder
```bash
cd Task3_Flask_Mini_WebApp
```

### Step 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Run the Flask app
```bash
python app.py
```

### Step 4 — Open in your browser
```
http://127.0.0.1:5000
```

---

## 🌐 Flask Routes

| Route | Method | Description |
|---|---|---|
| `/` | GET | Dashboard – list all tasks with stats |
| `/add` | GET | Show the Add Task form |
| `/add` | POST | Submit a new task |
| `/complete/<id>` | GET | Mark a task as completed |
| `/delete/<id>` | GET | Delete a task |
| `/about` | GET | About / project info page |

---

## 🖥 Sample Output

### Dashboard
```
┌─────────────────────────────────────────┐
│  ⚡ TaskFlow          🏠 Home  ➕  ℹ️   │
├─────────────────────────────────────────┤
│  📋 Task Dashboard         [➕ New Task] │
│                                         │
│  📦 4 Total  ⏳ 2 Pending  ✅ 2 Done   │
│                                         │
│  🔴 High  Set up Flask project ✔ Delete│
│  🟡 Med   Write README         ✔ Delete│
└─────────────────────────────────────────┘
```

### Add Task Form
```
  📝 Task Title *
  [ Complete Python assignment          ]

  📄 Description
  [ Add exception handling to weather.. ]

  🔥 Priority        🗂 Category
  [ 🟡 Medium    ▾]  [ Work          ]

  [➕ Add Task]  [Cancel]
```

### Flash Messages
```
✅  Task 'Complete Python assignment' added successfully!
🗑️  Task deleted successfully!
⚠️  Task title is required!
```

---

## 📄 Log File Sample (`logs/app.log`)

```
2026-05-15 16:30:00 | INFO    | Flask Mini Web App started.
2026-05-15 16:30:05 | INFO    | Index page loaded. Total tasks: 4
2026-05-15 16:30:12 | INFO    | New task added: ID=5, Title='Buy groceries'
2026-05-15 16:30:20 | INFO    | Task completed: ID=3, Title='Write README'
2026-05-15 16:30:35 | INFO    | Task deleted: ID=2
2026-05-15 16:30:40 | WARNING | 404 error: http://127.0.0.1:5000/unknown
```

---

## 🔧 Configuration

All configurable settings are at the top of `app.py`:

| Constant | Default | Description |
|---|---|---|
| `app.secret_key` | `"flask_mini_webapp..."` | Flask session secret key |
| `DATA_FILE` | `data/tasks.json` | Path to task storage file |
| `LOG_FILE` | `logs/app.log` | Path to log file |

---

## 🚀 Future Improvements

- [ ] User authentication (login / register)
- [ ] Task due dates and reminders
- [ ] Search and filter tasks by category/priority
- [ ] Export tasks to CSV/PDF
- [ ] REST API endpoints (Flask-RESTful)
- [ ] Database backend (SQLite via Flask-SQLAlchemy)

---

## 📸 Screenshots

> See the `screenshots/` folder after running the app.

---

## 👨‍💻 Author

**Your Name**
- GitHub : [@yourusername](https://github.com/yourusername)
- Email  : your.email@example.com

---

## 📃 License

Open-source under the [MIT License](https://opensource.org/licenses/MIT).

---

*Built with ❤️ using Python 3 & Flask*
