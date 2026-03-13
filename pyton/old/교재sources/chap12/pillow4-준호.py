from PIL import Image, ImageTk, ImageFilter  
import tkinter as tk
from tkinter import filedialog as fd
import numpy as np

im = None
tk_img = None

# 파일 메뉴에서 “열기”를 선택하였을 때 호출되는 함수
def open():
    global im, tk_img
    fname = fd.askopenfilename()
    im = Image.open(fname)
    tk_img = ImageTk.PhotoImage(im)
    canvas.create_image(250, 250, image=tk_img)
    window.update()

# 파일 메뉴에서 “종료”를 선택하였을 때 호출되는 함수
def quit():
    window.quit()

# 영사처리 메뉴에서 “열기”를 선택하였을 때 호출되는 함수
def image_rotate():
    global im, tk_img
    out = im.rotate(45) 
    tk_img = ImageTk.PhotoImage(out)
    canvas.create_image(250, 250, image=tk_img)
    window.update()

# 영사처리 메뉴에서 “열기”를 선택하였을 때 호출되는 함수
def image_blur():
    global im, tk_img
    out = im.filter(ImageFilter.BLUR)
    tk_img = ImageTk.PhotoImage(out)
    canvas.create_image(250, 250, image=tk_img)
    window.update()
def ch():
    global tk_img
    im_arrayOrigin = np.asarray(im)
    im_array = im_arrayOrigin.copy()
    for i in range(len(im_array)):
        for j in range(len(im_array[0])):
            mean=im_array[i][j][0]/3+im_array[i][j][1]/3+im_array[i][j][2]/3
            im_array[i][j][0]=im_array[i][j][1]=im_array[i][j][2]=mean
    img_mean = Image.fromarray(im_array)
    tk_img = ImageTk.PhotoImage(img_mean)
    canvas.create_image(250, 250, image=tk_img)
    window.update()
def light():
    global im, tk_img
    im_arrayOrigin = np.asarray(im)
    im_array = im_arrayOrigin.copy()
    for i in range(len(im_array)):
        for j in range(len(im_array[0])):
            if(im_array[i][j][0]+50>255):
                im_array[i][j][0] = 255
            else : 
                im_array[i][j][0] += 50
            if(im_array[i][j][1]+50>255):
                im_array[i][j][1] = 255
            else : 
                im_array[i][j][1] += 50
            if(im_array[i][j][2]+50>255):
                im_array[i][j][2] = 255
            else : 
                im_array[i][j][2] += 50
    img_mean = Image.fromarray(im_array)
    tk_img = ImageTk.PhotoImage(img_mean)
    canvas.create_image(250, 250, image=tk_img)
    window.update()
def dark():
    global im, tk_img
    im_arrayOrigin = np.asarray(im)
    im_array = im_arrayOrigin.copy()
    for i in range(len(im_array)):
        for j in range(len(im_array[0])):
            if(im_array[i][j][0]-100<0):
                im_array[i][j][0] = 0
            else : 
                im_array[i][j][0] -= 100
            if(im_array[i][j][1]-100<0):
                im_array[i][j][1] = 0
            else : 
                im_array[i][j][1] -= 100
            if(im_array[i][j][2]-100<0):
                im_array[i][j][2] = 0
            else : 
                im_array[i][j][2] -= 100
    img_mean = Image.fromarray(im_array)
    tk_img = ImageTk.PhotoImage(img_mean)
    canvas.create_image(250, 250, image=tk_img)
    window.update()
    

# 윈도우를 생성한다. 
window = tk.Tk()
canvas = tk.Canvas(window, width=500, height=500)
canvas.pack()

# 메뉴를 생성한다. 
menubar = tk.Menu(window)
filemenu = tk.Menu(menubar)
ipmenu = tk.Menu(menubar)
rgbmenu = tk.Menu(menubar)
filemenu.add_command(label="열기", command=open)
filemenu.add_command(label="종료", command=quit)
ipmenu.add_command(label="영상회전", command=image_rotate)
ipmenu.add_command(label="영상흐리게", command=image_blur)
rgbmenu.add_command(label="명암값", command=ch)
rgbmenu.add_command(label="밝게", command=light)
rgbmenu.add_command(label="어둡게", command=dark)
menubar.add_cascade(label="파일", menu=filemenu)
menubar.add_cascade(label="영상처리", menu=ipmenu)
menubar.add_cascade(label="영상변환", menu=rgbmenu)

window.config(menu=menubar)
window.mainloop()
