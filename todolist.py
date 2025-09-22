def add_task():
# get task from user
  task = input("enter task: ")
# define task status
  task_info= {"task": task, "completed": False}
#add task to list
  task_list.append(task_info)
  print("task added to list successfully")

def mark_task():
  # get list of uncomplete list
  incomplete_tasks= [task for task in task_list if task['completed']==False ]
      
  # show them to the user
  if len(incomplete_tasks)==0:
    print("no tasks to mark as complete")
    return
  for i, task in enumerate(incomplete_tasks):
    print(f"{i+1}={task['task']}")
    print("_"*30)

  # get the task from user
  task_number= int(input("choose the task to complete: "))
  # mark the task as completed
  incomplete_tasks[task_number -1]["completed"]= True
  # print a message to the user
  print("task marked completed")

def view_task():
   if not task_list:
      print ("no task to view")
      return
   for i, task in enumerate(task_list):
    #if task["completed"]:
     #  status= "✔"
   # else:
     #  status= "❌"
     status= "✔" if task["completed"] else "❌"
     print(f'{i+1}. {task["task"]} [{status}]')

message= ''' 1-Add tasks to a list
2- Mark task as complete
3- View tasks
4- Quit'''

task_list=[]

while True:
    print(message)
    choice= input("enter your choice")

    if choice== "1":
       add_task()
    elif choice== "2":
        mark_task()
    elif choice=="3":
        view_task()
    elif choice=="4":
        break
    else:
        print("invalid number, please try again")

