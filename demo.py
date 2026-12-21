def show_menu():
    print("\n--- Task Manager Demo ---")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Complete a task")
    print("4. Exit")

def main():
    tasks = [
        {"title": "Learn Python basics", "done": True},
        {"title": "Build a demo script", "done": False}
    ]

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                status = "✓" if task["done"] else " "
                print(f"{index}. [{status}] {task['title']}")

        elif choice == "2":
            new_task = input("Enter task description: ").strip()
            if new_task:
                tasks.append({"title": new_task, "done": False})
                print(f"Added: '{new_task}'")

        elif choice == "3":
            try:
                num = int(input("Enter task number to mark complete: "))
                if 1 <= num <= len(tasks):
                    tasks[num - 1]["done"] = True
                    print(f"Completed: '{tasks[num - 1]['title']}'")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
