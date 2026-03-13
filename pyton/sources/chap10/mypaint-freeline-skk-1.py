from tkinter import *

mycolor = "blue"
sx=0
sy=0

def newLine(event):
    global sx,sy
    sx, sy = ( event.x ), ( event.y )
    

def drawLine(event):
    global sx,sy
    ex, ey = ( event.x ), ( event.y )
    canvas.create_line( sx, sy, ex, ey,  fill = mycolor)
    sx, sy = ( event.x ), ( event.y )


def change_color():
    global mycolor
    mycolor="red"


window = Tk()
canvas = Canvas(window)
canvas.pack()

canvas.bind("<Button-1>", newLine)
canvas.bind("<B1-Motion>", drawLine)

button = Button(window, text="빨강색", command=change_color)
button.pack()
window.mainloop()
