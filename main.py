from datetime import datetime
from todo_cli.code.task_book_entry import TaskBookEntry, TaskStatus, Priority
from pathlib import Path
from todo_cli.code.task_book import TaskBook
import argparse


DATA_PATH = Path("to_do_list_file.json")


def add_task(args, tb):
    try:
        task = TaskBookEntry(
            description=args.description,
            status=TaskStatus.from_string(args.status),
            priority=Priority.from_string(args.priority),
            due_date=args.due_date,
            create_date=datetime.today().strftime("%Y-%m-%d")
        )

        tb.add_task(task)
        tb.save()
        print("Task added successfully.")
    except ValueError as e:
        print(f"Error: {e}")


def list_tasks(args, tb):

    tasks = tb.list_tasks(show_completed=args.completed)
    if args.sort:
        tasks = sorted(tasks, key=lambda t: t.priority)

    print("\n Your to-do list")

    for idx, task in enumerate(tasks, 1):
        status = task.status
        line = f"[{idx}] {task.description} | {status} | Due: {task.due_date} | Priority: {task.priority.name}"
        if args.verbose:
            line += f" | ID: {task.id}"
        print(line)
    if not tasks:
        print("(No tasks found.)")


def delete_task(args, tb):

    index = int(args.index) - 1
    deleted = tb.delete_task_by_index(index)
    if deleted:
        tb.save()
        print(f"Deleted task: {deleted.desc}")

    else:
        print("Invalid task index")


def update_status(args, tb):
    index = int(args.index)-1
    try:

        if tb.update_task_status_by_index(index, TaskStatus.string_to_task_status(args.status)):
            tb.save()
            tsk = tb.tasks[index]
            print(f"Updated task: {tsk.description}.")
        else:
            print("Invalid task index.")
    except ValueError as e:
        print(f"Error: {e}")

def valid_date(due_date:str):
    try:
        return datetime.strptime(due_date, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError("Date must be in YYYY-MM-DD format")

class MainHelper:

    def __init__(self):

        self.tb = TaskBook(DATA_PATH)



    def init(self):

        # sys.argv = ["tdl_cli", "list", "--sort", "--verbose"]
        # sys.argv = ["main", "update", "1", "In_Progress"]

        parser = argparse.ArgumentParser(description="To-Do List CLI App")
        subparsers = parser.add_subparsers(dest="command")

        # Add Task
        add_parser = subparsers.add_parser("add")
        add_parser.add_argument("description")
        add_parser.add_argument("status", choices=["started", "completed", "inprogress", "todo"],
                                help="Task status (case-insensitive): started, completed, inprogress, todo")
        add_parser.add_argument("--due_date", type=valid_date, default=datetime.today().strftime("%Y-%m-%d"), help="Format: YYYY-MM-DD")
        add_parser.add_argument("--priority", default=1,  type=int, choices=[1, 2, 3], help="1=High, 2=Medium, 3=Low")
        add_parser.set_defaults(func=add_task)

        # List Tasks
        list_parser = subparsers.add_parser("list", help="List all tasks")
        group = list_parser.add_mutually_exclusive_group()
        group.add_argument("--completed", action="store_true")
        group.add_argument("--uncompleted", dest="completed", action="store_false")
        list_parser.add_argument('--sort', action="store_true", help="Sort by priority")
        list_parser.add_argument('--verbose', action="store_true", help="Sort by priority")
        group.add_argument("--all", dest="completed", action="store_const", const=None)
        list_parser.set_defaults(func=list_tasks, completed=None)

        # Delete Task
        delete_parser = subparsers.add_parser("delete", help="Delete a task by index")
        delete_parser.add_argument("index", type=int)
        delete_parser.set_defaults(func=delete_task)

        # Update Task Status
        update_parser = subparsers.add_parser("update", help="Update task status")
        update_parser.add_argument("index")
        update_parser.add_argument("status", choices=["Started", "Completed", "In_Progress"])
        update_parser.set_defaults(func=update_status)

        # Execute
        args = parser.parse_args()
        if hasattr(args, 'func'):
            args.func(args, self.tb)
        else:
            parser.print_help()


if __name__ == '__main__':

    app = MainHelper()
    app.init()





