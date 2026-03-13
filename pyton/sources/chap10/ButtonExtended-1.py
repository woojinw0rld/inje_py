from tkinter import *

window = Tk()

window.title("ButtonTest")

button_list = []
state=[]

def click(key):
    button_list[key]["text"]='clicked'
    None # 필요없음
# width=8, height=4,
for i in range(4):
    def process(t=i):
        click(t)
    temp=Button(window, text="dummy", font=("Times 26 bold"),  width=8, height=4, command=process)
    # temp : 생성된 버튼 객체를 가리키는 핸들(참조 변수)
    temp.grid(row=0, column=i,sticky=S+N+E+W)
    button_list.append(temp)  # 초기화는 append()
  

window.mainloop()