import functions
import FreeSimpleGUI as toro

label = toro.Text("Type in a to-do")
input_box = toro.InputText(tooltip="Enter todo")
add_button = toro.Button("Add")

window = toro.Window('MY To-Do App', layout=[[label], [input_box, add_button]])
window.read()
window.close()



