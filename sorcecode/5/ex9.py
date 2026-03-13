import random
randNum = random.randint(0, 99)

inNum = int(input("복권번호를 입력하세요.(0에서 99까지): "))

print("당첨번호는 ", randNum)
rDigit1 = randNum//10
rDigit2 = randNum%10

inDigit1 = inNum//10
inDigit2 = inNum%10

if rDigit1==inDigit1 and rDigit2==inDigit2:
    print("상금은 100만원")
elif rDigit1==inDigit1 or rDigit2==inDigit2:
    print("상금은 50만원")
else :
    print("꽝")
