task =[]

def show_menu():
    print("\n to do list")
    print("1.add task")
    print("2.view task")
    print("3.mark task as done")
    print("4.delete task")
    print("5.exit")

def add_task():
    task = input("enter task: ")
    task.append({"task":task,"done":False})
    print(f"task '{task}'added!")

def view_task():
    if not task:
        print("no tasks yet!")
        return
        print("\nyour tasks:")
    for index, task in enumerate(task, start=1):
        status ="true" if task["done"]else"false"
             
def mark_done():
    view_task()
    if not task:
        return
    try:
        index = int(input("enter task number to mark done: "))-1
        if 0 <= index < len(task):
            task[index]["done"] = True
            print("marked as done!")
        else:
            print("invalid number!")
    except ValueError:
         print("plz enter a valid no.")

                
def delete_task():
    view_task()
    if not task:
          return
    try:
        index = int(input("enter task number to delete: "))-1
        if 0 <= index <len(task):
            removed = task.pop(index)
            print(f"deleted task:{removed['task']}")
        else:
            print("invalid number!")
    except ValueError:
        print("please enter a valid number.")

while True:
      show_menu()
      choice = input ("choose an option (1-5): ")
      if choice =='1':
            add_task()
      elif choice == '2':
            view_task()
      elif choice == '3':
            delete_task()
      elif choice =='4':
            print("byebye!")
            break
      else:
            print("invalid choice.try again.")
1