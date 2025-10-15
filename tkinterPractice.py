from PIL import Image as PILImage
from PIL import ImageTk
from tkinter import *

root = Tk()
root.title("Image Viewer")
root.geometry("1000x600")
root.configure(bg="lightblue")
root.resizable(False, False)
uploaded_image = PILImage.open("1raj.jpg")
img = ImageTk.PhotoImage(uploaded_image)
label = Label(root, image=img)
label.pack()
label2 = Label(root, text="This is an image of Rajveer", bg="lightblue", font=("Comic Sans MS", 20))
label2.pack()
root.mainloop()