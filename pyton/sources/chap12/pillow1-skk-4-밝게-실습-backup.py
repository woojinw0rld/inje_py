# PIL 모듈에서 몇 개의 클래스를 포함시킨다.  pyright: ignore[reportMissingImports]
from PIL import Image, ImageTk 

# tkinter 모듈을 포함시킨다. 
import tkinter as tk
import numpy as np

#img = Image.open("c:\\temp\\lenna.png")
#img = Image.open("c:/temp/chipmunk.png")

img = Image.open("lenna.png")

#console에 image 정보 출력
print (img.size, img.mode, img.format)

# 윈도우를 생성하고 윈도우 안에 캔버스를 생성한다. 
window = tk.Tk()
canvas = tk.Canvas(window, width=img.size[0], height=img.size[1])
canvas.pack()


# im_array = np.asarray(img)   # ValueError: assignment destination is read-only
im_array = np.asarray(img).copy()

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


# numpy 벡터 연산

# im_array = np.asarray(img).copy()
# im_array = np.clip(im_array + 50, 0, 255).astype(np.uint8)
# np.asarray(img)로 변환된 배열의 데이터 타입이 uint8일 경우, 덧셈 연산 시 오버플로우가 발생할 수 있음.

im_array = np.asarray(img).astype(np.int16)  # 오버플로우 방지
im_array = np.clip(im_array + 50, 0, 255).astype(np.uint8)

img_mean = Image.fromarray(im_array)

# tk 형식으로 영상을 변환한다. 
tk_img = ImageTk.PhotoImage(img_mean)

# tkinter의 캔버스에 영상을 표시한다. 
canvas.create_image(0,0, anchor=tk.NW,image=tk_img)

window.mainloop()


# numpy 벡터 연산
# im_array = np.asarray(img).copy()
# im_array = np.clip(im_array + 50, 0, 255).astype(np.uint8)
