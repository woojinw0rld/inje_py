import random

tries = 0
guess = 0
answer = random.randint(1, 128)

print("1부터 128 사이의 숫자를 맞추시오")

while guess != answer:
    guess = int(input("숫자를 입력하시오: "))
    tries = tries + 1
    print("시도횟수 : ", tries)
    if guess < answer:
        print("낮음!")
    if guess > answer:
        print("높음!")

if guess == answer:
     print("축하합니다. 시도횟수=", tries)
else:
     print("바보야! 정답은 ", answer)
