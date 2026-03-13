from tkinter import *

window = Tk()
window.title("User Info Form")

# 첫 번째 줄
frame1 = Frame(window)
frame1.pack(pady=5)

# widget의 width로 전체적인 Layout 조정

# 한 행을 widget의 width로 나누고, label은 label 내의 text 정렬을 지정한다
# Entry는 width가 곧 widget의 크기이다.
# 
# 텍스트를 오른쪽 정렬(East) → width=12 내에서, 라벨을 오른쪽 끝으로
L1 = Label(frame1, text="User Name:", width=12, anchor="e")
L1.pack(side=LEFT, padx=5)
E1 = Entry(frame1, bd=2, width=20)
E1.pack(side=LEFT, padx=5)

# 두 번째 줄
frame2 = Frame(window)
frame2.pack(pady=5)

L2 = Label(frame2, text="Password:", width=12, anchor="e")
L2.pack(side=LEFT, padx=5)
E2 = Entry(frame2, bd=2, show="*", width=20)
E2.pack(side=LEFT, padx=5)

window.mainloop()


# padx=5는 tkinter의 pack()에서 사용되는 수평 여백(padding in the x-direction) 설정
# 왼쪽과 오른쪽에 각각 5픽셀만큼의 여백을 추가
# 여백은 부모 컨테이너(window, Frame 등) 와의 간격
# |←--5px--→[Label]←--5px--→[Entry]←--5px--→|