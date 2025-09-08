class ToDoApp:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "done": False})

    def list_tasks(self):
        if not self.tasks:
            print("No tasks yet!")
        else:
            for i, t in enumerate(self.tasks, 1):
                status = "✔️" if t["done"] else "❌"
                print(f"{i}. {t['task']} [{status}]")

    def mark_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = True
        else:
            print("Invalid task number!")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
        else:
            print("Invalid task number!")
