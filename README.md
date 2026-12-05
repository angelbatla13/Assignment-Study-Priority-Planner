# Assignment & Study Priority Planner

A Python study planner that helps organize assignments and decide what to work on first.

## Features

- Add, view, update, and delete tasks
- Track each task’s status
- Search, filter, and sort tasks
- Calculate priority from urgency, importance, difficulty, and estimated effort
- Save command-line planner tasks in a CSV file
- Includes an optional Flask browser interface

## Priority calculation

The planner combines urgency, importance, difficulty, and estimated effort into a score.

- **Low:** 4–6
- **Medium:** 7–10
- **High:** 11–14

## Project files

- `pythonproject.py` — command-line planner and priority calculations
- `webapp.py` — Flask app and task API
- `templates/` — browser page
- `static/` — browser styles and scripts
- `tasks.csv` — CSV task storage for the Python planner


## Team:
- Angel Batla
- Suwaid Shah
- Chhavi Gulati
- Palak Deori
- Arjav Jain

## Run the Python planner

Open a terminal in this folder and run:

```bash
python pythonproject.py
python -m pip install flask
python webapp.py
