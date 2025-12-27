def get_todos(filepath):
    with open(filepath, 'r') as file:
        data=file.readlines()
    return data
def write_todos(filepath,todos_arg):
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)
