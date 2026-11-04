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
            valid = len (due_date) == 10 and due_date[2] == "/" and due_date [5]== "/"
            if valid :
                for date in due_date [:2] + due_date [3:5] + due_date [6:] 
                    if date not in "0123456789" :
                       valid = False
           if valid :
                break
           print("error message")
                      
                        




def find_task_by_id(tasks, task_id):

def display_task(task):

def edit_task(tasks):
   
def delete_task(tasks): 

def list_all_tasks(tasks):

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
             add_task(tasks , next_task_id)

           case "2":
                edit_task(tasks) 
           case "3":

           case "4":
           case "5":
           case "6":
           case "7":
           case "8":
           case "9":
               show_summary()
           case "10" :
              print("Good Luck")
           case _:
               print("invalid choice")
main()
