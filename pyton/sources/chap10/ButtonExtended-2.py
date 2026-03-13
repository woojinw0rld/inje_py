from tkinter import *

window = Tk()

window.title("ButtonTest")

button_list = []
state=[]
now_state = False

def click(index):
    global now_state
    #if(button_list[index]["text"] == 'O') :
        #return
    #elif(button_list[index]["text"] == 'X') : 
        #return 

    #원래 꺼
    # if(state[index]==False) :
    #     button_list[index]["text"]='O'
    #     state[index]=True
    # else :
    #     button_list[index]["text"]='X'
    #     state[index]=False

    if(now_state==False) :
        if(button_list[index]["text"] == 'X') :
            return
        button_list[index]["text"]='O'
        now_state=True
        state[index]=True
    elif(now_state == True) :
        if(button_list[index]["text"] == 'O') : 
            return 
        button_list[index]["text"]='X'
        now_state=False
        state[index]=False
    print(state)

row_index =0
col_index =0

for i in range(9):
    def process(t=i):
        click(t)
    temp=Button(window, font=("Times 26 bold"), width=8, height=4, command=process)
    temp.grid(row=row_index, column=col_index, sticky=S+N+E+W)
    col_index +=1
    if col_index > 2:
        row_index+=1
        col_index=0

    state.append(False) 
    button_list.append(temp)
  

window.mainloop() 