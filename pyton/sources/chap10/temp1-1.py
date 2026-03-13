from tkinter import *

window = Tk()
L1 = Label(window, text="User Name")
L1.pack( side = LEFT)
E1 = Entry(window, bd =2) #border
E1.pack(side = LEFT)

L2 = Label(window, text="Password")
L2.pack( side = LEFT)
E2 = Entry(window, bd =2) #border
E2.pack(side = LEFT)

window.mainloop()

# 단순 pack으로는 겹쳐진다 --> temp1-3.py