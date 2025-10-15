from tkinter import *

root = Tk()
root.title("Top Level Window Example")
root.geometry("400x300")
root.configure(bg="lightyellow")
root.resizable(False, False)
def open_new_window():
    new_window = Toplevel(root)
    new_window.title("New Window")
    new_window.geometry("300x200")
    new_window.configure(bg="lightcoral")
    new_window.resizable(False, False)
    label = Label(new_window, text="This is a new window", bg="lightcoral", font=("Arial", 14))
    label.pack(pady=50)
button = Button(root, text="Open New Window", command=open_new_window, font=("Arial", 14))
button.pack(pady=100)
root.mainloop()