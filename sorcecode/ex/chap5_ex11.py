cm = int(input("키 입력: "))
kg = int(input("몸무게 입력: "))

cm/=100
bmi = kg/(cm**2)

print("당신의 bmi: ",bmi)

if bmi>=25:
    print("과체중")
elif bmi<25.0 and bmi>18.5:
    print("적정체중")
elif bmi<18.5:
    print("저체중")