import FreeSimpleGUI as toro

from gui import window

label1 = toro.Text("upload file")
input_1 = toro.InputText()
button_1 = toro.FileBrowse()

label2 = toro.Text()
input_2 = toro.InputText()
button_2 = toro.FolderBrowse()


window1 = toro.Window(layout=[" File compression tool", [label1, input_1, button_1], [label2, input_2, button_2]])

window1.read()
window1.close()