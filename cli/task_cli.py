
import argparse
import requests
import json

BASE_URL = "http://127.0.0.1:8000/api/tasks/"


def send_request(method, url, **kwargs):
    try:
        response = requests.request(
            method,
            url,
            timeout=10,
            **kwargs
        )

        try:
            result = response.json()
        except ValueError:
            result = {"message": response.text or "Empty response"}

        if response.ok:
            print(json.dumps(result, indent=4))
        else:
            print(f"Error {response.status_code}:")
            print(json.dumps(result, indent=4))

    except requests.ConnectionError:
        print("Error: Django server is not running.")

    except requests.Timeout:
        print("Error: Request timed out.")

    except requests.RequestException as error:
        print("Request failed:", error)


def create_task(args):
    data = {
        "title": args.title,
        "description": args.description or "",
        "priority": args.priority,
    }

    if args.due_date:
        data["due_date"] = args.due_date

    send_request("POST", BASE_URL, json=data)


def list_tasks(args):
    params = {}

    if args.status:
        params["status"] = args.status

    if args.priority:
        params["priority"] = args.priority

    if args.search:
        params["search"] = args.search

    send_request("GET", BASE_URL, params=params)


def get_task(args):
    url = f"{BASE_URL}{args.task_id}/"
    send_request("GET", url)


def update_task(args):
    data = {}

    if args.title is not None:
        data["title"] = args.title

    if args.description is not None:
        data["description"] = args.description

    if args.priority is not None:
        data["priority"] = args.priority

    if args.status is not None:
        data["status"] = args.status

    if args.due_date is not None:
        data["due_date"] = args.due_date

    if not data:
        print("Please provide at least one field to update.")
        return

    url = f"{BASE_URL}{args.task_id}/"
    send_request("PATCH", url, json=data)


def delete_task(args):
    url = f"{BASE_URL}{args.task_id}/"
    send_request("DELETE", url)


def main():

    parser = argparse.ArgumentParser(description="Task Management CLI")

    subparsers = parser.add_subparsers(dest="command",required=True)

    ##################### create command #####################################################
    create_parser = subparsers.add_parser("create",help="Create a new task")

    create_parser.add_argument("--title",required=True,help="Task title")

    create_parser.add_argument(
        "--description",
        help="Task description",
        default=""
    )

    create_parser.add_argument(
        "--priority",
        choices=["low", "medium", "high"],
        default="medium"
    )

    create_parser.add_argument(
        "--due-date",
        help="Due date in ISO format, e.g. 2026-12-01T23:59:00"
    )

    create_parser.set_defaults(func=create_task)

    ############################# list all task ##################################################
    list_parser = subparsers.add_parser(
        "list",
        help="List all tasks"
    )

    list_parser.add_argument(
        "--status",
        choices=["pending", "completed"]
    )

    list_parser.add_argument(
        "--priority",
        choices=["low", "medium", "high"]
    )

    list_parser.add_argument(
        "--search",
        help="Search by title or description"
    )

    list_parser.set_defaults(func=list_tasks)

    ##################### get data using id ####################################################
    get_parser = subparsers.add_parser(
        "get",
        help="Get task by ID"
    )

    get_parser.add_argument(
        "task_id",
        type=int
    )

    get_parser.set_defaults(func=get_task)

    ################################### update command ###################################################
    update_parser = subparsers.add_parser(
        "update",
        help="Update an existing task"
    )

    update_parser.add_argument(
        "task_id",
        type=int
    )

    update_parser.add_argument("--title")
    update_parser.add_argument("--description")

    update_parser.add_argument(
        "--priority",
        choices=["low", "medium", "high"]
    )

    update_parser.add_argument(
        "--status",
        choices=["pending", "completed"]
    )

    update_parser.add_argument("--due-date")

    update_parser.set_defaults(func=update_task)

    ########################################### delete task command using id ########################################
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a task"
    )

    delete_parser.add_argument(
        "task_id",
        type=int
    )

    delete_parser.set_defaults(func=delete_task)

    args = parser.parse_args()

    args.func(args)


if __name__ == "__main__":
    main()
