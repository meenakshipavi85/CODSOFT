tasks = []
while True:
     print("\n--- TO DO LIST ---")
     print("1. Add Task")
     print("2. View Tasks")
     print("3. Delete Task")
     print("4. Exit")
     choice = input("Choose an option (1/2/3/4): ")
     if choice == "1":
          task = input("Enter new task: ")
          tasks.append(task)
          print("✅ Task addeed successfully!")
     elif choice == "2":
          if len(tasks) == 0:
               print("❌ No tasks found")
          else:
               print("\nYour Tasks: ")
               for i in range(len(tasks)):
                    print(f"{i+1}.{tasks[i]}")
     elif choice == "3":
          if len(tasks) == 0:
               print("❌ No tasks to delete")
          else:
               for i in range(len(tasks)):
                    print(f"{i+1}.{tasks[i]}")
               num = int(input("Enter task number to delete: "))
               if 1 <= num <= len(tasks):
                    removed = tasks.pop(num-1)
                    print(f"🗑️ Task '{romoved}' deleted")
               else:
                    print("❌ Invalid number")
     elif choice == "4":
          print("👋 Exiciting To-Do List. Bye!")
          break
     else:
          print("❌ Invaild choice, try again")
                
               