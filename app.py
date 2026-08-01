
        


if __name__ == "__main__":
    task_list = {}
    count = 1
    try:
        while True:
            print("------------------------------------------------------------------------------------")
            print("Welcome to CLI TO-DO App")
            print("------------------------------------------------------------------------------------")

            print("1. Add Task")
            if len(task_list)!= 0:
                print("2. Remove task")
                print("3. mark as done")
                print("4. view all tasks")
                print("5. exit app! (data will be lossed)!")
                
            print("------------------------------------")
            while True:
                try:
                    option = int(input("Enter the Option: "))
                    break
                except ValueError:
                    print("Enter proper input!!!!")
            print("-----------------------------------")
            
            if option == 1:
                task_name = input("Enter the Task Name:")
                task_details = input("Enter task details: ")
                while True:
                    try:
                        task_deadline = int(input("Enter deadline:"))
                        break
                    except ValueError:
                        print("Enter date as integer!(within the month only)")
                task = [task_name,task_details,task_deadline,False]

                #adding task to the dict
                task_list[count] = task
                count += 1
                print("Task Added !!")

            elif option == 2:

                if len(task_list) != 0:
                    for key in task_list:
                        print(key,":",task_list[key][0])

                    print("Enter the task id to remove")
                    remove = int(input("Enter Remove Task ID: "))
                    while True:
                        if remove in task_list:
                            del task_list[remove]
                            print("Removed!")
                            print("----------------------")
                            break
                        else:
                            remove = int(input("Enter Valid Remove id! : "))
                else:
                    print("There is no task to Remove!")

            elif option == 3:
                if len(task_list) != 0:
                    for key in task_list:
                        print(key,":",task_list[key][0])

                    print("Enter the task id to mark as done: ")

                    while True:
                        mark_as_done = int(input("Enter task id: "))

                        if mark_as_done in task_list:
                            if task_list[mark_as_done][3] == False:
                                task_list[mark_as_done][3] = not task_list[mark_as_done][3]
                                print("Congrats! Marked as Done!")
                                print("-----------------------")
                                break
                            else:
                                print("Don't worry you have alreadt competed this task!")
                                print(f"Do you want to mark again as 'not completed'")
                                while True:
                                    status = input("yes/no:")
                                    if status.lower() == "yes":
                                        task_list[mark_as_done][3] = not task_list[mark_as_done][3]
                                        print("Marked as undone!")
                                        print("---------------------------")
                                        break
                                    elif status.lower() == "no":

                                        break
                                    else:
                                        print("Enter a proper value!")
                                        print("-----------------------------")
                                break
                        else:
                            print("Enter a valid id")
                else:
                    print(f"There is no task to mark as Done :(")

            elif option == 4:
                for task in task_list:
                    print(task,":",task_list[task][0])
                print("------------------")
            elif option == 5:
                print("Thanks for using samZzz TO-DO app! ")
                break
            else:
                print("Enter Correct Option!")
                print("------------------")
    except ValueError:
        print(f"Something Went Wrong! SORRY:(")

            
            
