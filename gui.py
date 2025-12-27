import FreeSimpleGUI as sg
import functions
import time
import os
if not os.path.exists("todos.txt"):
    with open("todos.txt","w") as file:
        pass
sg.theme("Black")
clock=sg.Text("",key="time")
label=sg.Text("Type in a to-do")
input_box=sg.InputText(tooltip="Enter todo",key="todo")
add_button=sg.Button("Add",size=10)
list_box=sg.Listbox(values=functions.get_todos("todos.txt"),key='todos',enable_events=True,size=[45,10])
edit_button=sg.Button("Edit")
exit_button=sg.Button('Exit')
complete_button=sg.Button("Complete")
window=sg.Window("My to-do App", layout=[[clock],[label],[input_box,add_button],[list_box,edit_button,complete_button],[exit_button]],font=('Helvetica',20))
window.read()
while True:
    event,values =window.read(timeout=10)
    window["time"].update(value=time.strftime("%b %d, %Y %H: %M: %S"))
    print(event,values)
    match event:
        case 'Add':
            todos=functions.get_todos("todos.txt")
            new_todo=values['todo']+"\n"
            todos.append(new_todo)
            functions.write_todos("todos.txt",todos)
            window['todos'].update(values=todos)
        case 'Edit':
            try:
                todo_to_edit = values['todos'][0]
                new_todo = values['todo']+ '\n'
                todos = functions.get_todos("todos.txt")
                index = todos.index(todo_to_edit)
                todos[index]=new_todo
                functions.write_todos('todos.txt',todos)
                window['todos'].update(values=todos)
                window['todo'].update(value='')
            except IndexError:
                sg.popup("Please select an item first",font=('Helvetica',20))
        case 'Complete':
            try:
                todo_to_complete=values['todos'][0]
                todos=functions.get_todos("todos.txt")
                todos.remove(todo_to_complete)
                functions.write_todos("todos.txt",todos)
                window['todos'].update(values=todos)
                window['todo'].update(value='')
            except IndexError:
                sg.popup("Please select an item first",font=('Helvetica',20))
        case 'Exit':
            break
        case 'todos':

            window['todo'].update(value=values['todos'][0])
        case sg.WIN_CLOSED:
            break
window.close()