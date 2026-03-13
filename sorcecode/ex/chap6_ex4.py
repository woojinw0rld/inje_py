account = 1000
iza = 0.07
count = 1
while True:
    my_hope=account*(1+iza)**count
    print(f"{count}년 후 :{my_hope:.4f}")
    if my_hope > 2000:
        break
    count +=1

        