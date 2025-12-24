import os
import json

DEFAULT_PATH = os.path.join(os.path.dirname(__file__), "../data/todo.json")


class Storage:
    def __init__(self):
        self.content = []
        is_todo_json_exist = os.path.exists(DEFAULT_PATH)
        if is_todo_json_exist:
            self.get_json_data()
        else:
            self.init_todo_josn()

    def get_json_data(self):
        with open(DEFAULT_PATH, "r", encoding="utf-8") as file:
            self.content = json.load(file)

    def init_todo_josn(self):
        with open(DEFAULT_PATH, "w", encoding="utf-8") as file:
            json.dump(self.content, file, ensure_ascii=False, indent=4)

    def update(self, datas):
        if not datas or not isinstance(datas, list):
            print(f"datas is invalid value")
        with open(DEFAULT_PATH, "w", encoding="utf-8") as file:
            json.dump(datas, file, ensure_ascii=False, indent=4)
