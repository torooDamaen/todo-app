import FreeSimpleGUI as tor

from gui import window

label1 = tor.Text("upload file")
input_1 = tor.InputText()
button_1 = tor.FileBrowse()

label2 = tor.Text("folder path")
input_2 = tor.InputText()
button_2 = tor.FolderBrowse()


window1 = tor.Window( " File compression tool", layout=[[label1, input_1, button_1], [label2, input_2, button_2]])

window1.read()
window1.close()