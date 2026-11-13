# ______________________________
# Project Name: Student Planner {CSC111}
# Group Members:
# 1. الجوهره محمد الشريف - 447202504 -78687
# 2. سارة محمد العريفي - 447202227 - 78687
# ______________________________

def display_menu():
    print("STUDENT PLANNER")
    print("-" * 40)
    print("1. Add a task")
    print("2. Edit a task")
    print("3. Delete a task")
    print("4. Find a task by ID")
    print("5. List all tasks")
    print("6. List tasks by course")
    print("7. List tasks by priority")
    print("8. Mark a task as completed")
    print("9. View task summary")
    print("10. Exit")
    print("-" * 40)


def add_task(tasks, next_task_id):  # The function adds a new task to the task list.
    while True:  # We use a loop to make a sure valid title is entered.
        title = input("Task title: ").strip()
        if title == "":
            print("Please enter a title.")
        else:
            break
    while True:  # We use a loop to make sure the user enters a valid course name.
        course = input("Course name: ").strip()
        if course == "":
            print("Please enter a course name.")
        else:
            break

    while True:
        valid = False

        if len(due_date) == 10:
            if due_date[2] == "/" and due_date[5] == "/":
                valid = True

        if valid:
            for date in due_date[:2] + due_date[3:5] + due_date[6:]:
                if date not in "0123456789":
                    valid = False

        if valid:
            break

        print("Enter valid date (DD/MM/YYYY).")

    while True:  # We use match case to check the priority given by the user.
        choice_priority = input("Priority (1=High, 2=Medium, 3=Low): ").strip()
        match choice_priority:
            case "1":
                priority = "High"
                break
            case "2":
                priority = "Medium"
                break
            case "3":
                priority = "Low"
                break
            case _:
                print("Error: Enter 1, 2, or 3.")
    task = {
        "id": next_task_id,
        "title": title,
        "course": course,
        "due_date": due_date,
        "priority": priority,
        "status": "Pending"
    }  # We create a dictionary to store all the task information.
    tasks.append(task)
    print(f"Task added successfully. Task ID: {next_task_id}")
    return next_task_id + 1


def find_task_by_id(tasks, task_id):
    for task in tasks:  # We go through the task list to find the matching ID.
        if task["id"] == task_id:
            return task
    return None


def display_task(task):
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Course: {task['course']}")
    print(f"Due date: {task['due_date']}")
    print(f"Priority: {task['priority']}")
    print(f"Status: {task['status']}")


def edit_task(tasks):  # The function allows the user to edit an old task.
    task_id = input("Enter task ID: ").strip()  # We ask the user for the task ID.
    if task_id == "":  # We check if the ID is empty.
        print("Invalid task ID.")
        return
    for ch in task_id:  # We check that the ID contains only numbers.
        if ch not in "0123456789":
            print("Invalid task ID.")
            return
    task_id = int(task_id)
    if task_id <= 0:  # We check that the ID is a positive number.
        print("Invalid task ID.")
        return
    task = find_task_by_id(tasks, task_id)  # We search for the task using its ID.
    if task is None:
        print(f"Task {task_id} not found.")
        return

    # We display the options that the user can edit.
    print("1. Title")
    print("2. Course")
    print("3. Due date")
    print("4. Priority")
    print("5. Cancel")

    choice = input("Enter your choice: ").strip()
    match choice:  # We use match to check which information the user wants to edit.
        case "1":  # We keep asking until the user enters a valid title.
            while True:
                title = input("Task title: ").strip()

                if title == "":
                    print("title cannot be empty ")
                else:
                    task["title"] = title
                    print("Task updated successfully.")
                    break
        case "2":  # We keep asking until the user enters a valid course name.
            while True:
                course = input("Course name: ").strip()
                if course == "":
                    print("Course name cannot be empty")
                else:
                    task["course"] = course
                    print("Task updated successfully.")
                    break
        case "3":  # We keep asking until the user enters a date in the correct format.
            while True:
                due_date = input("Due date (DD/MM/YYYY): ").strip()
                valid = len(due_date) == 10 and due_date[2] == "/" and due_date[5] == "/"
                if valid:
                    for date in due_date[:2] + due_date[3:5] + due_date[6:]:
                        if date not in "0123456789":
                            valid = False
                if valid:
                    task["due_date"] = due_date
                    print("Task updated successfully.")
                    break
                print("Enter valid date (DD/MM/YYYY).")

        case "4":  # We ask the user to choose a new priority.
            while True:
                choice_priority = input("Priority (1=High, 2=Medium, 3=Low): ").strip()
                match choice_priority:
                    case "1":
                        task["priority"] = "High"
                        print("Task updated successfully.")
                        break
                    case "2":
                        task["priority"] = "Medium"
                        print("Task updated successfully.")
                        break
                    case "3":
                        task["priority"] = "Low"
                        print("Task updated successfully.")
                        break
                    case _:
                        print("Enter 1, 2, or 3.")
        case "5":
            print("Editing cancelled.")
        case _:
            print("Invalid choice.")


def delete_task(tasks):  # The function deletes a task from the task list.
    task_id = input("Enter task ID: ").strip()  # We ask the user for the task ID.
    if task_id == "":  # We check if the ID is empty.
        print("Invalid task ID.")
        return
    for ch in task_id:  # We check that the ID contains only numbers.
        if ch not in "0123456789":
            print("Invalid task ID.")
            return
    task_id = int(task_id)
    if task_id <= 0:  # We check that the ID is a positive number.
        print("Invalid task ID.")
        return
    task = find_task_by_id(tasks, task_id)  # We search for the task using its ID.
    if task is None:
        print(f"Task {task_id} not found.")
        return
    tasks.remove(task)  # We remove the task from the task list.
    print(f"Task was removed successfully. Task ID: {task_id}.")


def list_all_tasks(tasks):  # The function displays all tasks in the task list.

    if len(tasks) == 0:  # We check if the task list is empty.
        print("No tasks available.")
    else:
        print("--- All Tasks ---")

        for i in range(len(tasks)):  # We use a loop to display every task in the list.
            display_task(tasks[i])
            print("-" * 40)


def list_tasks_by_course(tasks):  # The function displays tasks that belong to a specific course.
    if len(tasks) == 0:  # We check if there are any tasks in the list.
        print("No tasks available.")
        return
    while True:  # We keep asking until the user enters a course name.
        course_name = input("Enter course name: ").strip().lower()
        if course_name == "":
            print("Course name cannot be empty.")
        else:
            break
    matching_tasks = [t for t in tasks if t[
        "course"].strip().lower() == course_name]  # We find the tasks that match the entered course name.
    if not matching_tasks:
        print("No tasks found for this course.")
    else:
        print(f"---Tasks for course: {course_name} ---")
        for task in matching_tasks:  # We display all the tasks that match the course.
            display_task(task)
            print("-" * 40)


def list_tasks_by_priority(tasks):  # The function displays tasks that have a specific priority.
    if len(tasks) == 0:  # We check if there are any tasks in the list.
        print("No tasks available.")
        return
    while True:  # We keep asking until the user enters a valid priority.
        choice_priority = input("Priority (1=High, 2=Medium, 3=Low): ").strip()
        match choice_priority:
            case "1":
                priority = "High"
                break
            case "2":
                priority = "Medium"
                break
            case "3":
                priority = "Low"
                break
            case _:
                print("Enter 1, 2, or 3.")
    matching_tasks = []  # We create an empty list to store the matching tasks.
    for task in tasks:  # We go through the tasks and check their priorities.
        if task["priority"] == priority:
            matching_tasks.append(task)

    if not matching_tasks:
        print(f"No tasks found with {priority} priority.")
    else:
        print(f"--- Tasks with {priority} priority ---")

        for task in matching_tasks:  # We display all the tasks with the selected priority.
            display_task(task)
            print("-" * 40)


def mark_task_completed(tasks):  # The function changes a task's status to Completed.

    task_id = input("Enter task ID: ").strip()  # We ask the user for the task ID.
    if task_id == "":  # We check if the ID is empty.
        print("Invalid task ID.")
        return
    for ch in task_id:  # We check that the ID contains only numbers.
        if ch not in "0123456789":
            print("Invalid task ID.")
            return
    task_id = int(task_id)

    if task_id <= 0:  # We check that the ID is a positive number.
        print("Invalid task ID.")
        return
    task = find_task_by_id(tasks, task_id)  # We search for the task using its ID.
    if task is None:  # To check if the task exsits.
        print(f"Task {task_id} not found.")
        return
    if task["status"] == "Completed":
        print(f"Task {task_id} is already completed.")
    else:
        task["status"] = "Completed"
        print(f"Task {task_id} marked as completed.")


def show_summary(tasks):  # The function displays a summary of all the tasks.

    total = 0
    completed = 0
    pending = 0
    for task in tasks:  # We go through the task list and count the tasks.
        total += 1
        if task["status"] == "Completed":
            completed += 1
        else:
            pending += 1
    if total == 0:  # We calculate the completion percentage.
        percentage = 100.0
    else:
        percentage = (completed / total) * 100
    print("--- Task Summary ---")
    print(f"Total tasks: {total}")
    print(f"Pending tasks: {pending}")
    print(f"Completed tasks: {completed}")
    print(f"Completion percentage: {percentage:.1f}%")


def main():
    tasks = []
    next_task_id = 1
    choice = "0"
    while choice != "10":
        display_menu()
        choice = input("Enter your choice: ").strip()
        match choice:  # We use match to run the function selected by the user.
            case "1":
                next_task_id = add_task(tasks, next_task_id)

            case "2":
                edit_task(tasks)

            case "3":
                delete_task(tasks)

            case "4":
                task_id = input("Enter task ID: ").strip()

                if task_id == "":
                    print("Invalid task ID.")
                    continue

                valid = True

                for ch in task_id:
                    if ch not in "0123456789":
                        valid = False

                if not valid:
                    print("Invalid task ID.")
                    continue

                task_id = int(task_id)

                if task_id <= 0:
                    print("Invalid task ID.")
                    continue

                task = find_task_by_id(tasks, task_id)

                if task is None:
                    print(f"Task {task_id} not found.")
                else:
                    print("--- Task Details ---")
                    display_task(task)

            case "5":
                list_all_tasks(tasks)

            case "6":
                list_tasks_by_course(tasks)

            case "7":
                list_tasks_by_priority(tasks)

            case "8":
                mark_task_completed(tasks)

            case "9":
                show_summary(tasks)

            case "10":
                print("Good Luck")

            case _:
                print("Invalid choice.")


main()  # We call the main function to start the program.=
