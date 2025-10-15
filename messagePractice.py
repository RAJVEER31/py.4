from tkinter import messagebox
from tkinter import *

root = Tk()
root.title("Message Box Example")
root.geometry("400x200")
root.configure(bg="lightgreen")
root.resizable(False, False)
def show_info():
    messagebox.showinfo("Information", "very good game.")
def show_warning():
    messagebox.showwarning("HA HA", "virus installed!!.")

button1 = Button(root, text="Show Info", command=show_info, font=("Arial", 14)).pack(pady=20)
button2 = Button(root, text="install", command=show_warning, font=("Arial", 14)).pack(pady=20)
root.mainloop()
