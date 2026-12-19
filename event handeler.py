from tkinter import *

window = Tk()
window.title("Event Handler")
window.geometry("100x100")

def handle_keypress(event):
    """Peint the charecter assocated to the  key pressed"""
    print(event.char)
    
    
window.bind("<key>", handle_keypress)

def handle_click(event):
    print("\nThe button was clicked")
    
button = Button(text="Click me")
button.pack()

button.bind("<Button-1>", handle_click)

window.mainloop()
