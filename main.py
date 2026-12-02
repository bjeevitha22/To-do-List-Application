
tasks = []

while True:

    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # ADD TASK
    if choice == "1":

        task = input("Enter your task: ")

        tasks.append({
            "name": task,
            "completed": False
        })

        print("Task Added Successfully!")

    # VIEW TASKS
    elif choice == "2":

        if len(tasks) == 0:
            print("No Tasks Available!")

        else:
            print("\n===== YOUR TASKS =====")

            for i, task in enumerate(tasks, start=1):

                if task["completed"]:
                    status = "Completed"
                else:
                    status = "Pending"

                print(i, ".", task["name"], "-", status)

    # MARK TASK AS COMPLETED
    elif choice == "3":

        if len(tasks) == 0:
            print("No Tasks Available!")

        else:
            task_no = int(input("Enter task number: "))

            if task_no >= 1 and task_no <= len(tasks):

                tasks[task_no - 1]["completed"] = True

                print("Task Marked as Completed!")

            else:
                print("Invalid Task Number!")

    # DELETE TASK
    elif choice == "4":

        if len(tasks) == 0:
            print("No Tasks Available!")

        else:
            task_no = int(input("Enter task number to delete: "))

            if task_no >= 1 and task_no <= len(tasks):

                deleted_task = tasks.pop(task_no - 1)

                print(deleted_task["name"], "Deleted Successfully!")

            else:
                print("Invalid Task Number!")

    # EXIT
    elif choice == "5":

        print("Thank You for Using To-Do List Application!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
