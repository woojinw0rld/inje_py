import time

fsecond = int(time.time())

sceday=fsecond%(24*60*60)
m=sceday%(60*60)//60
h=sceday//(60*60)
h=(h+9)%24

print(h,"시",m,"분")