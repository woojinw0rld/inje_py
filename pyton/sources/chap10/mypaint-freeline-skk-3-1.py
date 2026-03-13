from tkinter import *

mycolor = "blue"
sx = 0
sy = 0
current_lines = []   # 현재 그리고 있는 선 묶음
all_lines = []       # 전체 그리기 작업 리스트

def start_draw(event):
    global sx, sy, current_lines
    sx, sy = event.x, event.y
    current_lines = []  # 새 선 묶음 시작

def draw(event):
    global sx, sy
    ex, ey = event.x, event.y
    line_id = canvas.create_line(sx, sy, ex, ey, fill=mycolor)
    current_lines.append(line_id)
    sx, sy = ex, ey

def end_draw(event):
    # 하나의 선 객체로 저장
    if current_lines:
        all_lines.append(current_lines[:])  # 복사해서 저장

def change_color():
    global mycolor
    mycolor = "red"

def undo(event=None):
    if all_lines:
        last_group = all_lines.pop()
        for line_id in last_group:
            canvas.delete(line_id)

# 윈도우 및 캔버스 설정
window = Tk()
canvas = Canvas(window, width=500, height=400, bg="white")
canvas.pack()
canvas.focus_set()  # 키보드 입력을 캔버스가 받도록

# 이벤트 바인딩
canvas.bind("<Button-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", end_draw)
canvas.bind("<KeyPress-BackSpace>", undo)

# 버튼
button = Button(window, text="빨강색", command=change_color)
button.pack()

window.mainloop()


# 마우스 버튼을 누른 시점부터, 떼는 시점까지를 [하나의 선 묶음(선 객체)]으로 간주
# 여러 선분이 연속으로 그려질 수 있지만, 이것들을 하나의 "그리기 작업"으로 간주
# Backspace 키를 누르면 가장 최근의 그리기 작업 전체를 삭제


# 마우스를 누르면 새 리스트(current_lines) 시작
# 마우스를 움직일 때마다 canvas.create_line()으로 선을 그리고 그 ID를 current_lines에 저장
# 마우스를 떼면 current_lines를 전체 선 묶음 리스트(all_lines)에 추가
# Backspace 키를 누르면 all_lines에서 마지막 요소를 꺼내 모두 삭제