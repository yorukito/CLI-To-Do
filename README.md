## CLI To-Do

A colorful, interactive CLI task manager built with Python.

## Features

Interactive menus for adding, editing, and removing tasks.

Priority-based color coding.

Filter tasks by Priority or Category.

Data persistence using JSON.

"Mark as Done" toggle with visual progress tracking.

## Prerequisites

typer

rich

inquirer

## Installation

This project uses uv for dependency management.

1. 

# Interactive CLI To-Do List

A terminal-based Task Manager featuring a beautiful UI, interactive prompts, and persistent storage.

## Key Features
- **Interactive UI:** Powered by `Inquirer` for smooth navigation.
- **Color-Coded Priorities:** Uses `Rich` to highlight Urgent vs. Low priority tasks.
- **Task Management:** Complete CRUD (Create, Read, Update, Delete) cycle.
- **Persistence:** All tasks are saved to a local `tasks.json` file.

## Installation

1. **Clone the repo:**
   ```bash
   git clone https://github.com/yorukito/CLI-To-Do
   cd CLI-To-Do
   ```

2. **Install Dependencies**
   
    If you have uv installed, simply run:

    ```bash 
    uv sync
    ```
    This will automatically create a virtual environment and install typer, rich, and inquirer.

3. **Run the application**
   
    You can run the app directly through uv without manually activating the environment:
    ```bash
    uv run main.py
    ```
---
## 📸 Preview

### Main Dashboard
![Main Table View](screenshots/menu.png)

### Interactive Add Task
![Adding a Task](screenshots/add_task.png)

### Clear table 
![View Task Table](screenshots/view_tasks.png)
