"""Topic 16: Mini project - To-do list app"""

FILE_NAME = "tasks.txt"


def load_tasks():
    try:
        with open(FILE_NAME, encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


def main():
    tasks = load_tasks()
    while True:
        print("\n1) Show  2) Add  3) Remove  4) Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            task = input("New task: ").strip()
            if task:
                tasks.append(task)
                save_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks)
            try:
                number = int(input("Task number to remove: "))
                if number < 1:
                    raise IndexError
                print("Removed:", tasks.pop(number - 1))
                save_tasks(tasks)
            except (ValueError, IndexError):
                print("Invalid number.")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose 1 to 4.")


if __name__ == "__main__":
    main()

# PRACTICE
# 1. Add an option to mark a task as done.
# 2. Add an option to clear all tasks.
