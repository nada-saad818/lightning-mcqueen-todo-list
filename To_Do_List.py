import json
import os

# Load tasks if the file exists
if os.path.exists("tasks.json"):

    file = open("tasks.json", "r")
    data = json.load(file)
    file.close()

    tasks = data["tasks"]
    done = data["done"]

else:

    tasks = []
    done = []


# Function to save tasks
def save():

    data = {
        "tasks": tasks,
        "done": done
    }

    file = open("tasks.json", "w")
    json.dump(data, file)
    file.close()


while True:

    print("\n===== LIGHTNING MCQUEEN'S TO-DO LIST =====")
    print("1. Add a task")
    print("2. View my to-do list")
    print("3. Mark a task as done")
    print("4. Remove a task")
    print("5. Quit")

    choice = input("What's the move, champ? ")

    # Add Task
    if choice == "1":

        task = input("Enter the task: ")

        tasks.append(task)
        done.append(False)

        save()

        print("Task added successfully!")

    # View Tasks
    elif choice == "2":

        if len(tasks) == 0:

            print("Your to-do list is empty.")

        else:

            print("\n===== YOUR TASKS =====")

            for i in range(len(tasks)):

                if done[i]:

                    print(i + 1, "[✓]", tasks[i])

                else:

                    print(i + 1, "[ ]", tasks[i])

    # Mark Task as Done
    elif choice == "3":

        if len(tasks) == 0:

            print("No tasks available.")

        else:

            number = int(input("Enter task number: "))

            if number >= 1 and number <= len(tasks):

                done[number - 1] = True

                save()

                print("Task marked as completed!")

            else:

                print("Invalid task number.")

    # Remove Task
    elif choice == "4":

        if len(tasks) == 0:

            print("No tasks available.")

        else:

            number = int(input("Enter task number: "))

            if number >= 1 and number <= len(tasks):

                tasks.pop(number - 1)
                done.pop(number - 1)

                save()

                print("Task removed successfully!")

            else:

                print("Invalid task number.")

    # Quit
    elif choice == "5":

        print("Good luck in the race, Lightning McQueen!")
        break

    # Invalid Choice
    else:

        print("Invalid choice. Please try again.")