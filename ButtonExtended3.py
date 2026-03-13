from tkinter import *
from tkinter import messagebox
window = Tk()

window.title("ButtonTest")

button_list = []
state=[0]*9  
# state=[0 for _ in range(9)]
turn=True

def winner():
    wins =[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for line in wins :
        a,b,c = line
        if state[a]==state[b]==state[c] !=0:
            return state[a]
    return 0

def reset_game():
    global state, turn, button_list
    state = [0] * 9
    turn = True
    for button in button_list:
        button["text"] = ""

def click(index):
    global turn   
    if state[index]== 0 :
        if turn == True:
            button_list[index]["text"]='O'
            state[index]=1 # 칸 차지
            turn = False
        else : 
            button_list[index]["text"]='X'
            state[index]=2 # 칸 차지
            turn = True

        win = winner()
        if win == 1:
            result = messagebox.askquestion("게임 종료", "O가 이겼습니다. 다시 하시겠습니까?")
            if result == 'yes':
                reset_game()
            else : 
                window.quit()
            return
        elif win == 2 :
            result = messagebox.askquestion("게임 종료", "X가 이겼습니다. 다시 하시겠습니까?")
            if result == 'yes':
                reset_game()
            else : 
                window.quit()
            return
        elif 0 not in state :
            messagebox.askquestion("무승부", "계속하시겠습니까?")
            if result == 'yes':
                reset_game()
            else : 
                window.quit()
            return
        

for i in range(9):
    def process(t=i):
        click(t)
    
    row = i//3
    column = i%3

    temp=Button(window, font=("Times 26 bold"), width=8, height=4, command=process)
    temp.grid(row=row, column=column, sticky=S+N+E+W)
    
    button_list.append(temp)

window.mainloop()