for i in range(1, 100 ,1):
    if i % 10 == 3 or i % 10 == 6 or i % 10 == 9:
        print(i," 짝!")
    elif i // 10 == 3 or i // 10 == 6 or i // 10 == 9:
        print(i," 짝!")
    else:
        print(i)