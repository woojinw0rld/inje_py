from tkinter import *

window = Tk()
window.title("My Calculator")
display = Entry(window, width=33, bg="yellow")
display.grid(row=0, column=0, columnspan=5)

button_list = [
'7',  '8',  '9',  '/',  'C',
'4',  '5',  '6',  '*',  '//',
'1',  '2',  '3',  '-',  '**',
'0',  '.',  '=',  '+',  ' ' ]

def click(key):
    if key == "=":
        result = eval(display.get())
        s = str(result)
        display.insert(END, "=" + s)
    elif key =="C":
        display.delete(0,'end')  # END --> literal 'end', like EOF of C language
    elif key == "BS":
        #strlen=len(display.get())   # OK
        strlen=display.index('end')  # OK, too. 
        display.delete(strlen-1,'end') 
    else:
        display.insert(END, key)

row_index = 1
col_index = 0
for button_text in button_list:
    def process(t=button_text):
        click(t)
    Button(window, text=button_text, width=5, 	
		command=process).grid(row=row_index, column=col_index)
    col_index += 1
    if col_index > 4:
        row_index += 1
        col_index = 0

# Creating a photoimage object to use image 
photo = PhotoImage(file = "Backspace.png") 
Button(window,image = photo, width=25, height=15, command=lambda x="BS" : click(x)).grid(row=4, column=4) 
window.mainloop()