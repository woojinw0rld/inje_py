age = int(input("강아지의 나이 입력: "))

if age<=2:
    human=age*10
elif age>2:
    human=20+((age-2)*4)
print(human)