# To-Do List - compatible with old Python versions

try:
    input = raw_input  # for very old Python 2
except NameError:
    pass


def main():
    my_tasks = []

    while True:
        print("")
        print("1. Add task")
        print("2. View tasks")
        print("3. Exit")
        choice = input("Choose: ")

        if choice == "1":
            task = input("Enter task: ")
            my_tasks.append(task)
            print("Task added!")
        elif choice == "2":
            if not my_tasks:
                print("No tasks yet.")
            else:
                for i, task in enumerate(my_tasks, 1):
                    print(f"{i}.{task}")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()