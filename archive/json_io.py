import json
from typing import List

from datetime import  datetime
from todo_cli.code.task_book_entry import  TaskBookEntry


class JsonReader:
    # def __init__(self):
    #
    #     # self.file_name = ""
    @staticmethod
    def read_json(file_name: str):

        try:

            with open(file_name, 'r') as f:

                tasks = json.load(f, object_hook=custom_decoder)

        except (FileExistsError, FileNotFoundError):

            print(f"This file {file_name} that  you are trying to open does not exist.")

        except Exception as e:

            print(f"Caught {type(e).__name__}")

        return tasks


        # # This block of code can be used when we store data in ndjson file
        # try:
        #
        #     with open(file_name, 'r') as f:
        #
        #         for line in f:
        #
        #             decoded_task = json.loads(line, object_hook=custom_decoder)
        #             tasks.append(decoded_task)
        # except (FileExistsError, FileNotFoundError):
        #
        #     print(f"This file {file_name} that  you are trying to open does not exist.")
        #
        # except IOError as e:
        #
        #     print(f"An I/o error occurred {e}")

        # return tasks

    @staticmethod
    def tokenise(user_command: str, separator: str):

        tokens = user_command.strip().split(separator)

        return tokens

    @staticmethod
    def list_to_tbe(tokens: List[str]):

        if tokens:
            status = TaskBookEntry.string_to_task_status(tokens[1])
            task_obj = TaskBookEntry(tokens[0], status, tokens[-1], tokens[2], tokens[3])
            return task_obj
        else:

            return False

    @staticmethod
    def list_to_map(tokens: List[str]):

        task_dict = {}
        task_dict['description'] = tokens[0]
        task_dict["status"] = TaskBookEntry.string_to_task_status(tokens[1])
        task_dict["create_date"] = tokens[-1]
        task_dict["due_date"] = tokens[2]
        task_dict["priority"] = tokens[3]

        return task_dict



# In this class we defined a custom encoder to encode task class to json


class CustomEncoder(json.JSONDecoder):

    def default(self, obj):

        if isinstance(obj, datetime):

            print(" here ....")

            return obj.isoformat()

        if hasattr(obj, "__dict__"):
            print("dict ...")

            return self._serialize_dict(obj.__dict__)

        return super().default(obj)

    def _serialize_dict(self, d):

        result = {}

        for key, value in d.items():

            result[key] = self._serialize_value(value)

        return result

    def _serialize_value(self, value):

        if isinstance(value, (list, tuple)):

            return [self._serialize_value(v) for v in value]

        elif isinstance(value, dict):

            return {k: self._serialize_value(v) for k, v in value.items()}

        elif isinstance(value, datetime):
            return value.isoformat()

        elif hasattr(value, "__dict__"):

            return self._serialize_dict(vars(value))

        else:

            return value
# In this class we defind a fuction to convert json dic to a Taskbook entry object


def custom_decoder(d):
    if 'create_date' in d:

        try:

            d['create_date'] = datetime.fromisoformat(d['create_date'])

        except (ValueError, TypeError):

            print(f"his {d['create_date'] } is not supported")

        if 'due_date' in d:

            try:

                d['due_date'] = datetime.fromisoformat(d['due_date'])

            except (ValueError, TypeError):

                print(f"his {d['due_date']} is not supported")

        if 'description' in d and 'status' in d and 'due_date' in d and 'create_date' in d and 'priority' in d:

            return TaskBookEntry(**d)

        return d










