
import unittest
from datetime import datetime
from todo_cli.code.task_book import TaskBook
from todo_cli.code.task_book_entry import TaskBookEntry, TaskStatus, Priority
from pathlib import Path


class TestTaskBook(unittest.TestCase):

    def setUp(self):
        self.test_path = Path("tests/test_tasks.json")
        self.test_path.parent.mkdir(parents=True, exist_ok=True)
        if self.test_path.exists():
            self.test_path.unlink()
        self.tb = TaskBook(self.test_path)

    def tearDown(self):
        if self.test_path.exists():
            self.test_path.unlink()

    def test_add_and_list_task(self):
        entry = TaskBookEntry("Test Task", TaskStatus.STARTED, "2025-12-31", Priority.HIGH)
        self.tb.add_task(entry)
        tasks = self.tb.list_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0].description, "Test Task")

    def test_delete_task_by_index(self):
        entry = TaskBookEntry("Delete Me", TaskStatus.STARTED, "2025-12-31", Priority.HIGH)
        self.tb.add_task(entry)
        result = self.tb.delete_task_by_index(0)
        self.assertTrue(result)
        self.assertEqual(len(self.tb.list_tasks()), 0)

    def test_update_status(self):
        entry = TaskBookEntry("Status Test", TaskStatus.STARTED, "2025-12-31", Priority.LOW)
        self.tb.add_task(entry)
        result = self.tb.update_task_status_by_index(0, TaskStatus.COMPLETED)
        self.assertTrue(result)
        self.assertEqual(self.tb.list_tasks()[0].status, TaskStatus.COMPLETED)

    def test_filter_completed(self):
        e1 = TaskBookEntry("Incomplete", TaskStatus.STARTED, "2025-12-31", Priority.LOW)
        e2 = TaskBookEntry("Done", TaskStatus.COMPLETED, "2025-12-31", Priority.LOW)
        self.tb.add_task(e1)
        self.tb.add_task(e2)
        completed = self.tb.list_tasks(show_completed=True)
        uncompleted = self.tb.list_tasks(show_completed=False)
        self.assertEqual(len(completed), 1)
        self.assertEqual(len(uncompleted), 1)
        self.assertEqual(completed[0].description, "Done")
        self.assertEqual(uncompleted[0].description, "Incomplete")

    def test_get_sorted_tasks_by_priority(self):

        e1 = TaskBookEntry("Low_Priority_Task", TaskStatus.TODO, datetime.today().strftime("%Y-%m-%d"), Priority.LOW)
        e2 = TaskBookEntry("High_priority_task", TaskStatus.INPROGRESS, datetime.today().strftime("%Y-%m-%d"), Priority.HIGH)
        self.tb.add_task(e1)
        self.tb.add_task(e2)
        sorted_list = self.tb.get_sorted_tasks_by_priority()
        self.assertEqual(sorted_list[0].description, "High_priority_task")
        self.assertEqual(sorted_list[0].status, TaskStatus.INPROGRESS)
        self.assertEqual(sorted_list[1].status, TaskStatus.TODO)

    def test_invalid_task_index(self):

        e1 = TaskBookEntry("Test Index", TaskStatus.TODO, "2026-01-25", Priority.LOW)
        e2 = TaskBookEntry("Task Indx 2", TaskStatus.INPROGRESS, "2026-01-24", Priority.LOW)
        e3 = TaskBookEntry("Task Indx 3", TaskStatus.TODO, "2026-01-21", Priority.HIGH)
        self.tb.add_task(e1)
        self.tb.add_task(e2)
        self.tb.add_task(e3)

        task = self.tb.delete_task_by_index(5)
        self.assertFalse(task)

    def test_load_corrupted_json(self):

        with open(self.test_path, 'w') as f:
            f.write("{ this is not valid json }")

        tb = TaskBook(self.test_path)
        self.assertEqual(len(tb.tasks), 0)


if __name__ == "__main__":

    unittest.main(verbosity=2)

