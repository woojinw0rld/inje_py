year = int(input("출생연도 입력: "))

endyear = year%10

if endyear == 0 or endyear == 5:
    print("월요일")
elif endyear == 1 or endyear == 6:
    print("화요일")
elif endyear == 2 or endyear == 7:
    print("수요일")
elif endyear == 3 or endyear == 8:
    print("목요일")
else:
    print("금요일")