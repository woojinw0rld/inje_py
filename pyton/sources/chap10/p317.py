from tkinter import *

window = Tk()
canvas = Canvas(window)
canvas.pack()

canvas.create_rectangle( 0, 0, 20, 20,  fill = "red")
canvas.create_oval( 20, 20, 40, 40,  fill = "green")

window.mainloop()
