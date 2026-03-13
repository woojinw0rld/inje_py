#도전문제.Chapter10.page298(1)
from tkinter import *

def paint(event):
    global lastx, lasty
    x, y = (event.x),(event.y)
    canvas.create_line(lastx,lasty,x,y,fill = "black")
    lastx,lasty = x,y

def activate_paint(event): 
    global lastx, lasty
    lastx, lasty = (event.x),(event.y)   

def release(event):
    global lastx, lasty

    if (lastx, lasty) == (event.x,event.y):
        canvas.create_line(lastx,lasty,lastx+1,lasty+1)
    # 마지막한점을 보강해서 그린다... 그런데 그냥 x,y 각각 1씩 증가시키면 방향성이 문제안되나....

lastx,lasty = None, None

window = Tk()
canvas = Canvas(window)
canvas.pack()
canvas.bind('<B1-Motion>',paint)
#canvas.bind('<ButtonPress-1>', activate_paint)  #B1-Press
canvas.bind('<Button-1>', activate_paint)  # 왼쪽버튼클릭, WM_LBUTTONDOWN , 바로 위라인과 동일하다 skk
canvas.bind('<ButtonRelease-1>',release)   # 왼쪽버튼 떼었을떄, WM_LBUTTONUP ,B1-Release와 동일
window.mainloop()
