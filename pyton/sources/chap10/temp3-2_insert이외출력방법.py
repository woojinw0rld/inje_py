from tkinter import *

window = Tk()

var = StringVar()  # 텍스트 변수 생성

entry = Entry(window, textvariable=var)  # 변수와 연결
entry.pack()

# 값을 출력 (set으로)
var.set("Hello Entry")

window.mainloop()
