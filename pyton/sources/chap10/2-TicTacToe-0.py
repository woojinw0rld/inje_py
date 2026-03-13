from tkinter import *
from tkinter import messagebox

window = Tk()

window.title("TicTacToe")

button_list = []
state=[]
turn=1

# 승패 판정 함수 추가
def check_winner():
    # 가로 체크
    for i in range(3):
        if state[i*3] == state[i*3+1] == state[i*3+2] != 0:
            return state[i*3]
    
    # 세로 체크
    for i in range(3):
        if state[i] == state[i+3] == state[i+6] != 0:
            return state[i]
    
    # 대각선 체크
    if state[0] == state[4] == state[8] != 0:
        return state[0]
    if state[2] == state[4] == state[6] != 0:
        return state[2]
    
    return 0  # 승부가 나지 않음

def is_board_full():
    return 0 not in state

def reset_game():
    global state, turn
    state = [0] * 9
    turn = 1
    for button in button_list:
        button["text"] = ""

def click(index):
    global turn
    if(state[index]==0) : # python false == 0;
        state[index]=turn
        if(turn==1) :   
            button_list[index]["text"]='O'
            turn=2
        else :
            button_list[index]["text"]='X' 
            turn=1
    
    # 승패 판정 추가
    winner = check_winner()
    if winner != 0:
        if winner == 1:
            result = messagebox.askquestion("게임 종료", "O가 승리했습니다!\n다시 하시겠습니까?")
        else:
            result = messagebox.askquestion("게임 종료", "X가 승리했습니다!\n다시 하시겠습니까?")
        
        if result == 'yes':
            reset_game()
        else:
            window.quit()
    elif is_board_full():
        result = messagebox.askquestion("게임 종료", "무승부입니다!\n다시 하시겠습니까?")
        if result == 'yes':
            reset_game()
        else:
            window.quit()
    
    print(state)
    None

row_index = 0
col_index = 0
for i in range(9):
    def process(t=i):
        click(t)
    b=Button(window, font=("Times 26 bold"), width=8, height=4, command=process)
    b.grid(row=row_index, column=col_index, sticky=S+N+E+W)
    #print(b)
    button_list.append(b)
    state.append(0) 

    col_index += 1
    if col_index > 2:
        row_index += 1
        col_index = 0

window.mainloop()