from models import Task
from .storage import Storage


class TaskService:
    def __init__(self):
        self.storage = Storage()
        self.tasks = [Task.from_dict(item) for item in self.storage.content]

    def _get_pending_tasks(self):
        return [task for task in self.tasks if task.status == Task.STATUS_PENDING]

    def _get_done_tasks(self):
        return [task for task in self.tasks if task.status == Task.STATUS_DONE]

    def list(self, filter_type=None):
        if not self.tasks:
            return False
        mapper = {
            None: self._get_pending_tasks,
            "all": lambda: self.tasks,
            "pending": self._get_pending_tasks,
            "done": self._get_done_tasks,
        }

        getter = mapper.get(filter_type)
        if not getter:
            return False

        tasks = getter()
        return tasks

    def add(self, task):
        if not task:
            return False
        task_title_list = [ts.title for ts in self.tasks]
        is_exist = False
        for title in task_title_list:
            if title == task:
                is_exist = True
        if is_exist:
            return False
        else:
            id = self._next_id()
            task_dict = {
                "id": id,
                "title": task,
                "status": Task.STATUS_PENDING,
            }
            task_ins = Task.from_dict(task_dict)
            self.tasks.append(task_ins)
            self._persist()
            return task

    def done(self, id: int):
        if not id:
            return False
        for task in self.tasks:
            if task.id == id:
                task.mark_done()
                self._persist()
                return True
        return False

    def _persist(self):
        self.storage.update([ts.to_dict() for ts in self.tasks])

    def _next_id(self):
        return max((t.id for t in self.tasks), default=0) + 1


class CLIController:
    def __init__(self, args):
        self.args = args
        self.task_service = TaskService()

    def run(self):
        if self.args.all:
            result = self.task_service.list("all")
            if not result:
                print("list error")
            else:
                for task in result:
                    self._log_uniform(task)
        elif self.args.pending:
            result = self.task_service.list("pending")
            if not result:
                print("list pedding error")
            else:
                for task in result:
                    self._log_uniform(task)
        elif self.args.done:
            # self.task_service.list("done")
            result = self.task_service.list("done")
            if not result:
                print("list done error")
            else:
                for task in result:
                    self._log_uniform(task)
        else:
            command_name = self.args.command
            value = self.args.value
            self.solve(command_name, value)

    def solve(self, command, value=None):
        if command == "add":
            result = self.task_service.add(value)
            if not result:
                print("add error")
            else:
                print(f"{result} has been added")
        elif command == "list":
            if not value:
                result = self.task_service.list()
                if not result:
                    print("error")
                else:
                    for task in result:
                        self._log_uniform(task)

            else:
                filter_type = value[:2]
                res = self.task_service.list(filter_type=filter_type)
                if not result:
                    print("error")
                else:
                    for task in result:
                        self._log_uniform(task)
        elif command == "done":
            if not value:
                raise ValueError("value must to be support")
            try:
                done_id = int(value)
                if not done_id:
                    print("done_id must be exist")
                done_result = self.task_service.done(done_id)
                if done_result:
                    print(f"task {done_id} has done")
                else:
                    print(f"task {done_id} already done")
            except Exception as e:
                raise ValueError(f"value must be int str,{e}")

    def _log_uniform(self, item: Task):
        print(f"[{item.id}] {item.title}  | {item.status} | {item.created_at}")
