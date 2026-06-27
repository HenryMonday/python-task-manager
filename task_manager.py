import json

class taskmanager:
    tasks = [ ]
    task = []

    def show_menu():
        print("""
        ===== TASK MANAGER =====
        1. Add Task
        2. View Tasks
        3. Complete Task
        4. View Completed Tasks
        5. Delete Completed Task
        6. Exit
        """)
        
    def __init__(self, task, completed, priority):
        self.completed = completed
        self.priority = priority
        self.user = task, completed, priority



    def add_task(self):
        task = input("Enter task: ").lower()
        self.tasks.append(task)
        print(tasks)

    # JSON READ AND WRITE
    def save_tasks(self):
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)
        print("Tasks saved successfully!")

    def load_tasks(self):
        global tasks
    # Exception handling
        try:
            with open("tasks.json", "r") as file:
                tasks = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            tasks = []

    def view_tasks(self):
        task = []

        if len(task) == 0:
            print("No active task")
            return
        else:
            count = 1
            print("Active Tasks:")
            for task in tasks: 
                print(f"{count}. {task['name']}")
                count += 1
        print()

    
    def complete_task(self):
        completed = input("Enter completed task: ").lower()
            
        for task in tasks:
            if task["name"].strip().lower() == completed:
                task["completed"] = True
                print(f"{task['name']} is completed")
                return

        print("Task not found")


    def view_completed_task(self):
        found = False
        count = 1
        print("==== Completed Tasks ====")
        for task in tasks:
            if task["completed"] == True:
                print(f"{count}. {task['name']}")
                count += 1
                found = True

        if not found:
            print("No completed tasks")

    def delete_task(self):
        taskname = input("Enter task name to delete: ").lower()

        for task in tasks:
            if task["name"].lower() == taskname:
                tasks.remove(task)
                print(f"{taskname} deleted successfully!")
                return
        
        print("Task Notfound!")


    load_tasks()      

# main loop
    while True:
        show_menu()
        user_choice = input("Select option: ")


        if user_choice == "1":
            add_task()
            save_tasks()

        elif user_choice == "2":
            view_tasks()
            
        elif user_choice == "3":
            complete_task()
            save_tasks()

        elif user_choice == "4":  
            view_completed_task()
        
        elif user_choice == "5":
            delete_task()
            save_tasks()

        elif user_choice == "6":
            print("Exiting filemanager. ..")
            break
        else:
            print("Not found... Invalid option!")


