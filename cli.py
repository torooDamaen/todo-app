from functions import get_todos, write_todos
import time

now = time.strftime('%b %d,%Y %H-%M-%S')
print("today is :", now)

while True:
    user_action = input("type add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    # match user_action:
    #     case 'add':
    if user_action.startswith('add'):
        todo = user_action[4:]

        todos= get_todos()


        todos.append(todo + '\n')

        write_todos("todos.txt", todos)


    elif user_action.startswith('show'):
        todos= get_todos()


        for index, items in enumerate(todos):
            items = items.strip("\n")
            row = f"{index + 1}-{items}"
            print(row)
    elif user_action.startswith('edit'):
        # number = int(input("enter number of item to edit: "))
        # new_number = number -1
         try:
            number = user_action[5:]
            new_number = int(number) - 1

            todos= get_todos()

            new_item = input("enter new item: ")
            todos[new_number]= new_item + '\n'


            write_todos("todos.txt", todos)
         except ValueError:
            print("you enter a wrong command")
         continue


    elif user_action.startswith('complete'):
        # number = int(input("enter number of item to complete: "))
        try:
            number = user_action[9:]
            todos= get_todos()

            index = int(number) -1
            item_removed = todos[index]
            todos.pop(index)

            write_todos("todos.txt", todos)

            message = f"the {item_removed} todos was removed"
            print(message)
        except ValueError:
            print("wrong Value")
        except IndexError:
            print("out of range")

    elif user_action.startswith('exit'):
        break
    else:
        print("command is invalid")
print("Goodbye")

