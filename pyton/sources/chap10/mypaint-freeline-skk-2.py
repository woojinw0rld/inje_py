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

def ToLastPoint(event):
    global sx,sy
    ex, ey = ( event.x ), ( event.y )
    canvas.create_line( sx, sy, ex, ey,  fill = mycolor)


def change_color():
    global mycolor
    mycolor="red"


window = Tk()
canvas = Canvas(window)
canvas.pack()

canvas.bind("<Button-1>", newLine)
canvas.bind("<B1-Motion>", drawLine)
canvas.bind('<ButtonRelease-1>',ToLastPoint)   
#마지막점을 안그리는 것 같아 추가했을 뿐임.....[도전p318.py] 참고

button = Button(window, text="빨강색", command=change_color)
button.pack()
window.mainloop()
