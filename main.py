# Import functions from task_manager.task_utils package
from task_manager.task_utils import (
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
    tasks
)


# Define the main function
def main():
    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            try:
                title = input("Enter task title: ")
                description = input("Enter task description: ")
                due_date = input("Enter due date (YYYY-MM-DD): ")

                add_task(title, description, due_date)

            except ValueError as error:
                print("Error:", error)

        elif choice == "2":
            try:
                if not tasks:
                    print("No tasks available.")
                    continue

                for index, task in enumerate(tasks, start=1):
                    status = "Completed" if task["completed"] else "Pending"
                    print(f"{index}. {task['title']} - {status}")

                index = int(input("Enter task number: "))
                mark_task_as_complete(index)

            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            view_pending_tasks()

        elif choice == "4":
            calculate_progress()

        elif choice == "5":
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
