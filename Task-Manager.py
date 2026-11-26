# Task Manager Application in Python

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks found! Your list is empty.")
    else:
        print("\n--- Your Tasks ---")
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def main():
    tasks = []
    while True:
        print("\n=== Task Manager ===")
        print("1. View All Tasks")
        print("2. Add New Task")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ").strip()
        
        if choice == '1':
            show_tasks(tasks)
        elif choice == '2':
            task = input("Enter the task description: ").strip()
            if task:
                tasks.append(task)
                print(f"'{task}' added successfully!")
            else:
                print("Task cannot be empty.")
        elif choice == '3':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice! Please choose between 1 to 3.")

if __name__ == "__main__":
    main()
