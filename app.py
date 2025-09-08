from todo import ToDoApp

def main():
    todo = ToDoApp()

    while True:
        print("\n--- ToDo App ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            task = input("Enter task: ")
            todo.add_task(task)
        elif choice == "2":
            todo.list_tasks()
        elif choice == "3":
            index = int(input("Task number: ")) - 1
            todo.mark_done(index)
        elif choice == "4":
            index = int(input("Task number: ")) - 1
            todo.delete_task(index)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
