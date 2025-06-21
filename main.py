import json
import os

FILENAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f)

def add_task():
    task = input("Enter new task: ")
    tasks = load_tasks()
    tasks.append({"task": task, "done": False})
    save_tasks(tasks)
    print(f"✅ Added task: {task}")

def mark_done():
    tasks = load_tasks()
    list_tasks(show_index=True)
    try:
        index = int(input("Enter task number to mark as done: "))
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
            save_tasks(tasks)
            print(f"✅ Marked task {index} as done.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("❌ Please enter a valid number.")

def list_tasks(show_index=False):
    tasks = load_tasks()
    if not tasks:
        print("📭 No tasks found.")
        return
    print("\n📋 Your Tasks:")
    for i, task in enumerate(tasks):
        status = "✓" if task["done"] else "✗"
        if show_index:
            print(f"{i}: [{status}] {task['task']}")
        else:
            print(f"[{status}] {task['task']}")
    print()

def main_menu():
    while True:
        print("\n===== To-Do CLI Menu =====")
        print("1. Add Task")
        print("2. Mark Task as Done")
        print("3. List Tasks")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_task()
        elif choice == '2':
            mark_done()
        elif choice == '3':
            list_tasks()
        elif choice == '4':
            print("👋 Exiting... Have a productive day!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()
