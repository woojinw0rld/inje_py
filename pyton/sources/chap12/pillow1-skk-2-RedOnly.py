# PIL 모듈에서 몇 개의 클래스를 포함시킨다. 
from PIL import Image, ImageTk 

# tkinter 모듈을 포함시킨다. 
import tkinter as tk
import numpy as np

#img = Image.open("c:\\temp\\lenna.png")
img = Image.open("lenna.png")
#img = Image.open("chipmunk.png")

#console에 image 정보 출력
print (img.size, img.mode, img.format)

# 윈도우를 생성하고 윈도우 안에 캔버스를 생성한다. 
window = tk.Tk()
canvas = tk.Canvas(window, width=img.size[0], height=img.size[1])
canvas.pack()


# im_array = np.asarray(img)   
# --> 하단 im_array[i][j][1]= 0 에서 값을 수정하려면 ValueError 발생생
# ValueError: assignment destination is read-only
# copy()가 필요한 이유: asarray()는 읽기 전용 배열을 반환하기 때문에 
# 직접 수정하려면 복사가 필요합니다.
# 참고 :  https://bobbyhadz.com/blog/valueerror-assignment-destination-is-read-only
im_array = np.asarray(img).copy()

print(im_array.shape)
print(type(img))
print(type(im_array))

for i in range(len(im_array)):
    for j in range(len(im_array[0])):
        im_array[i][j][0]=im_array[i][j][2]=0 #Red only

# im_array[:, :, 1:] = 0  # 벡터 방식으로 G, B 채널 0 설정

# 혹은
# im_array[:, :, 1] = 0  # 녹색 채널 0,  
# 행열 전체 픽셀을 돌면서 마지막 차원의 index 1 은 0으로 a[i][j][1] =0 
# im_array[:, :, 2] = 0  # 파랑 채널 0

img_mean = Image.fromarray(im_array)
print(type(img_mean))
# tk 형식으로 영상을 변환한다. 
tk_img = ImageTk.PhotoImage(img_mean)
print(type(tk_img))
# tkinter의 캔버스에 영상을 표시한다. 
canvas.create_image(0,0, anchor=tk.NW,image=tk_img)

window.mainloop()


