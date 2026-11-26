
# Task Management API

A Task Management application built using Django,
Django REST Framework, SQLite and Python CLI.

## Features

- Create, read, update and delete tasks
- Filter tasks by status and priority
- Search tasks by title and description
- Mark tasks as complete or incomplete
- Assign priority levels
- Store task information in SQLite
- CLI interface for task operations
- Input validation and error handling
- Django Admin support

## Technologies

- Python
- Django
- Django REST Framework
- SQLite
- Requests
- Argparse

## Installation

Clone the repository

cd task_management

Create virtual environment:
python -m venv venv

Activate environment:

Windows:
venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Run migrate:

python manage.py migrate

Start server:

python manage.py runserver

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/tasks/ | Create task |
| GET | /api/tasks/ | List tasks |
| GET | /api/tasks/id/ | Retrieve task |
| PATCH | /api/tasks/id/ | Partial update |
| DELETE | /api/tasks/id/ | Delete task |
| PATCH | /api/tasks/id/status/ | Complete task |


## CLI Usage

Create:

python cli/task_cli.py create --title "ML project" --description "Implement ml project" --priority high --due-date "2026-12-01T23:59:00"

List:

python cli/task_cli.py list

Search:

python cli/task_cli.py list --search django

Filter:

python cli/task_cli.py list --priority high

Get:

python cli/task_cli.py get 1

Update:

python cli/task_cli.py update 1 --title "New title"

Delete:

python cli/task_cli.py delete 1

Update status:

python cli/task_cli.py update 6 --status completed

## Task Fields

- title: Task title
- description: Task description
- status: pending or completed
- priority: low, medium or high
- created_at: Creation timestamp
- due_date: Optional deadline

## Assumptions

- Every task has a unique ID.
- New tasks are pending by default.
- Default priority is medium.
- Due date is optional.
- Due dates cannot be in the past.
- SQLite is used for persistent storage.
- CLI communicates with the API through HTTP.
