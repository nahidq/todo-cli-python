from enum import Enum
import uuid
from typing import Optional, Dict
from datetime import datetime


class TaskStatus(Enum):
    STARTED = "Started"
    COMPLETED = "Completed"
    UNKNOWN = "unknown"
    INPROGRESS = "In_Progress"
    TODO = "To_Do"

    @staticmethod
    def from_string(status: str) -> "TaskStatus":
        status = status.strip().lower()
        mapping = {"started": TaskStatus.STARTED,
                   "completed": TaskStatus.COMPLETED,
                   "inprogress": TaskStatus.INPROGRESS,
                   "todo": TaskStatus.TODO
                   }
        if status in mapping:
            return mapping.get(status, TaskStatus.TODO)

        raise ValueError(f"Invalid status Value: {status}")


class Priority(Enum):
    HIGH = 1
    LOW = 2

    @staticmethod
    def from_string(value: str) -> "Priority":
        mapping = {
            "1": Priority.HIGH,
            "2": Priority.LOW,
            "high": Priority.HIGH,
            "low": Priority.LOW
        }
        value = str(value).lower()
        if value in mapping:
            return mapping[value]
        raise ValueError(f"Invalid priority: {value}")


class TaskBookEntry:
    """
    Represent a single task in the to-do list.
    Each task has a unique UUID, description, status, priority, due date, and creation timestamp.
    """

    def __init__(
            self,
            description: str,
            status: TaskStatus,
            due_date: str,
            priority: Priority,
            task_index: Optional[str] = None,
            create_date: Optional[str] = None,
    ):
        self.task_index = str(uuid.uuid4()) if index is None else index
        self.description = description.strip()
        self.status = status
        self.priority = priority
        self.due_date = due_date
        self.create_date = create_date or datetime.today().strftime("%Y-%m-%d")

    def to_dict(self) -> Dict:
        return {
            "task_index": self.task_index,
            "description": self.description,
            "status": self.status.value,
            "priority": self.priority.value,
            "due_date": self.due_date,
            "create_date": self.create_date

        }

    @staticmethod
    def from_dict(data: Dict) -> "TaskBookEntry":
        return TaskBookEntry(
            task_index=data.get("task_index"),
            description=data["description"],
            status=TaskStatus.string_to_task_status(data["status"]),
            priority=Priority.str_to_priority(data["priority"]),
            due_date=data["due_date"],
            create_date=data["create_date"]

        )

    def __repr__(self) -> str:
        return (
            f"TaskEntry(id={self.task_index}, description='{self.description}', status={self.status}, "
            f"due_date={self.due_date}, priority={self.priority}, create_date={self.create_date})"
        )
