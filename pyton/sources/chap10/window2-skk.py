from tkinter import *

window = Tk()
button1 = Button(window, text="클릭하세요!")
button1.pack()
button2 = Button(button1, text="또 클릭하세요!")
button2.pack()
window.mainloop()
