from tkinter import *

mycolor = "blue"
sx = 0
sy = 0
lines = []  # 선들의 ID를 저장할 리스트

def newLine(event):
    global sx, sy
    sx, sy = event.x, event.y

def drawLine(event):
    global sx, sy
    ex, ey = event.x, event.y
    line_id = canvas.create_line(sx, sy, ex, ey, fill=mycolor)
    lines.append(line_id)  # 그려진 선 ID 저장
    sx, sy = ex, ey

def change_color():
    global mycolor
    mycolor = "red"

def undo_last_line(event):
    if lines:
        last_line = lines.pop()
        canvas.delete(last_line)

# 메인 윈도우
window = Tk()
window.title("선 그리기 및 취소")

# 캔버스 설정
canvas = Canvas(window, width=500, height=400, bg="white")
canvas.pack()
canvas.focus_set()  # 키보드 입력을 받을 수 있도록 포커스 설정

# 이벤트 바인딩
canvas.bind("<Button-1>", newLine)
canvas.bind("<B1-Motion>", drawLine)
canvas.bind("<KeyPress-BackSpace>", undo_last_line)  # 키 이벤트는 반드시 캔버스에 바인딩

# 버튼
button = Button(window, text="빨강색", command=change_color)
button.pack()

window.mainloop()

# 이 프로그램은 하나의 선객체 내에서 제일나중에 그린 선을 삭제하고 있음. 
# button을 누르고 그린후 버튼을 떼었을때까지 그려진 전체를 하나의 선객체로 간주하고   
# 제일나중에 그린 선객체 전체를 삭제하는 프로그램으로 수정
