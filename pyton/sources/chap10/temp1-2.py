from tkinter import *

window = Tk()
window.title("User Info Form")

# 첫 번째 줄--> Frame 생성
frame1 = Frame(window)
frame1.pack(pady=5)

L1 = Label(frame1, text="User Name:")
L1.pack(side=LEFT, padx=5)
E1 = Entry(frame1, bd=1)  #bd=2는 border width, 즉 테두리 두께를 설정하는 옵션
E1.pack(side=LEFT, padx=5)

# 두 번째 줄-->두번째 Frame 생성
frame2 = Frame(window)
frame2.pack(pady=5)

L2 = Label(frame2, text="Password:")
L2.pack(side=LEFT, padx=5)
E2 = Entry(frame2, bd=2, show="*")
E2.pack(side=LEFT, padx=5)

window.mainloop()

# 입력 필드(Entry)가 수직으로 동일한 위치에 배치되도록 수정 ---> temp1-3.py