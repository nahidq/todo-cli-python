
import string
from typing import List
import json
from todo_cli.code.task_book_entry import TaskBookEntry, TaskStatus
from pathlib import Path
from typing import Optional


class TaskBook:

    """
        Manage a collection of TaskEntry items and handles persistence to JSON file.

    """

    def __init__(self, storage_path: str):

        self.path = Path(storage_path)
        self.next_index = 0  # number of tasks in a task book

        self.tasks: List[TaskBookEntry] = []
        self._load()

    def _load(self):

        if self.path.exists():

            try:
                with open(self.path, 'r') as f:
                    data = json.load(f)
                    self.tasks = [TaskBookEntry.from_dict(item) for item in data]

            # except json.JSONDecoder:
            except ValueError as e:
                print(f"Warning: Could not decode JSON.{e}.")
        else:
            self.tasks = []

        self.next_index = len(self.tasks)

    def save(self):

        with open(self.path, 'w') as f:
            json.dump([(task.to_dict()) for task in self.tasks], f, indent=2)

    #  Return list of tasks according to the sent filters
    def list_tasks(self, show_completed: Optional[bool] = None) -> List[TaskBookEntry]:

        if show_completed is None:
            return self.tasks
        elif show_completed:
            return [t for t in self.tasks if t.status == TaskStatus.COMPLETED]
        else:
            return [t for t in self.tasks if t.status != TaskStatus.COMPLETED]

        # return [t for t in self.tasks if (t.status == TaskStatus.COMPLETED) == show_completed]

    def add_task(self, task: TaskBookEntry):

        task.task_index = self.next_index

        self.tasks.append(task)
        self.next_index += 1
        return True

    def delete_task_by_index(self, task_index: int) -> bool:

        if 0 <= task_index < len(self.tasks):
            del self.tasks[task_index]
            return True

        return False

    def update_task_status_by_index(self, task_index: int, new_status: TaskStatus) -> bool:

        if 0 <= task_index < len(self.tasks):
            self.tasks[task_index].status = new_status
            return True

        return False

    # lists all task by the priority in descending order
    def get_sorted_tasks_by_priority(self) -> List[TaskBookEntry]:
        return sorted(self.tasks, key=lambda t: t.priority.value)

    def get_task_by_index(self, index: int) -> Optional[TaskBookEntry]:
        if 0 <= index < len(self.tasks):
            return self.tasks[index]
        return None

    # def get_index(self):
    #     return self.next_index

    def clear_all_tasks(self):
        self.tasks.clear()
        self.save()


