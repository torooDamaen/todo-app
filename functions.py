FILEPATH = 'todos.txt'

def get_todos(filepath=FILEPATH):
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local


def write_todos(filepath, todos_local):
    with open(FILEPATH, 'w') as file_local:
        file_local.writelines(todos_local)