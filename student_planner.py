# ______________________________
# Project Name: Student Planner {CSC111}
# Group Members: 
# 1. الجوهره محمد الشريف - 447202504 -78687
# 2. سارة محمد العريفي - 447202227 - 78687
# ______________________________
def display_menu():
  print("STUDENT PLANNER")
  print("-" * 40 )
  print("1. Add a task " )
  print ("2. Edit a task " )
  print ("3. Delete a task " )
  print ("4. Find a task by ID " ) 
  print ("5. List all tasks " ) 
  print ("6. List tasks by course ") 
  print ("7. List tasks by priority " )
  print ("8. Mark a task as completed " )
  print("9. View task summary ")
  print("10. Exit ")
  print("-" * 40 ) 

def add_task(tasks, next_task_id):
    while True:
        title = input("Task title: ") .strip()
        if title == "":
           print("error message ") 
        else:
           break
        
    while True:
        course = input("Course name: ") .strip()
        if course == "":
            print("error message ")
        else:
            break
   while True:
            due_date = input("Due date (DD/MM/YYYY): ").strip()
            valid = len(due_date) == 10 and due_date[2] == "/" and due_date[5]== "/"
            if valid :
                for date in due_date[:2] + due_date[3:5] + due_date[6:] 
                    if date not in "0123456789" :
                       valid = False
           if valid :
                break
           print("error message") #("Error: Enter valid date (DD/MM/YYYY")
   while True :
          choice_priority = input (" Priority (1=High, 2=Medium, 3=Low): ") .strip()
          match choice_priority :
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
               print("error message") #("Error: Enter 1, 2, or 3. ")
  print(f"Task added successfully. Task ID: {next_task_id}")
  return next_task_id +1 
def find_task_by_id(tasks, task_id):
  

def display_task(task):
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Course: {task['course']}")
    print(f"Due date: {task['due_date']}")
    print(f"Priority: {task['priority']}")
    print(f"Status: {task['status']}")
def edit_task(tasks):
   
def delete_task(tasks): 

def list_all_tasks(tasks):
  if len(tasks) == 0:
    print("No Tasks")
  else:
    print("---All tasks---")
    for i in range(len(tasks)):
        display_task(task[i])
        if i != len(tasks) - 1:
          
        print("-" * 40)
          

def list_tasks_by_course(tasks):

def list_tasks_by_priority(tasks):

def mark_task_completed(tasks):

def show_summary(tasks):

def main():
   tasks= []
   next_task_id = 1
   choice = 0

   while choice != "10" :
       display_menu()
       choice = input("Enter your choice: ").strip()
       match choice:
           case "1":
             next_task_id = add_task(tasks , next_task_id)
           case "2":
             edit_task(tasks) 
           case "3":
             delete_task(tasks)
           case "4":
             
           case "5":
             list_all_tasks(tasks)
           case "6":
             list_tasks_by_course(tasks)
           case "7":
             list_tasks_by_priority(tasks)
           case "8":
             mark_task_completed(tasks)
           case "9":
             show_summary()
           case "10" :
              print("Good Luck")
           case _:
             print("invalid choice")
main()
