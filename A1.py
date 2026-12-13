from tkinter import *

window=Tk()
window.title("Event Handler")
window.geometry("100x100")

#Event Handler for Key Press
def handle_keypress(event):
    print(event.char)

window.bind("<Key>", handle_keypress)

#Event Handler for Button Click
def handle_button_click(event):
    print("The Button has been clicked!")


button=Button(window,text="Click Me!")
button.pack()
button.bind("<Button-1>",handle_button_click)
window.mainloop()
