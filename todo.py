import json
import os

FILE = "tasks.json"

# ---------------- LOAD & SAVE ----------------
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------------- ADD TASK ----------------
def add_tasks(tasks):
    try:
        n = int(input("\nHow many tasks do you want to add? "))
    except:
        print("Enter a valid number!")
        return

    for _ in range(n):
        print("\n--- New Task ---")
        task = input("Task: ")
        date = input("Date (YYYY-MM-DD): ")
        time = input("Time (HH:MM): ")

        tasks.append({
            "task": task,
            "date": date,
            "time": time,
            "done": False
        })

    save_tasks(tasks)
    print("Tasks added successfully!")

# ---------------- SHOW TASKS ----------------
def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks found!")
        return

    print("\nYour Tasks:")
    for i, t in enumerate(tasks, start=1):
        status = "Done" if t["done"] else "Pending"
        print(f"{i}. {t['task']} | {t['date']} {t['time']} | {status}")

# ---------------- MARK DONE ----------------
def mark_done(tasks):
    show_tasks(tasks)

    try:
        num = int(input("\nEnter task number to mark as done: "))

        if 0 < num <= len(tasks):
            tasks[num - 1]["done"] = True
            save_tasks(tasks)
            print("Task marked as DONE!")
        else:
            print("Invalid number!")

    except:
        print("Enter a valid number!")

#DELETE TASK
def delete_task(tasks):
    show_tasks(tasks)

    try:
        num = int(input("\nEnter task number to delete: "))

        if 0 < num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed['task']}")
        else:
            print("Invalid number!")

    except:
        print("Enter valid number!")

#UPDATE TASK
def update_task(tasks):
    show_tasks(tasks)

    try:
        num = int(input("\nEnter task number to update: "))

        if 0 < num <= len(tasks):
            task = tasks[num - 1]

            print("\nLeave blank if no change")

            new_task = input("New task name: ")
            new_date = input("New date (YYYY-MM-DD): ")
            new_time = input("New time (HH:MM): ")

            if new_task:
                task["task"] = new_task
            if new_date:
                task["date"] = new_date
            if new_time:
                task["time"] = new_time

            save_tasks(tasks)
            print("Task updated successfully!")

        else:
            print("Invalid number!")

    except:
        print("Enter valid number!")

# ---------------- REPORT ----------------
def report(tasks):
    date = input("\nEnter date (YYYY-MM-DD): ")

    done = 0
    pending = 0

    for t in tasks:
        if t["date"] == date:
            if t["done"]:
                done += 1
            else:
                pending += 1

    print("\nREPORT")
    print("Date:", date)
    print("Completed:", done)
    print("Pending:", pending)

# ---------------- MAIN ----------------
def main():
    tasks = load_tasks()

    print("\nSmart To-Do App Started!")
    print("Commands: add | done | delete | update | report | show | exit")

    while True:
        command = input("\nEnter command: ").lower()

        if command == "add":
            add_tasks(tasks)

        elif command == "done":
            mark_done(tasks)

        elif command == "delete":
            delete_task(tasks)

        elif command == "update":
            update_task(tasks)

        elif command == "report":
            report(tasks)

        elif command == "show":
            show_tasks(tasks)

        elif command == "exit":
            print("Goodbye!")
            break

        else:
            print("Invalid command!")

#RUN
if __name__ == "__main__":
    main()