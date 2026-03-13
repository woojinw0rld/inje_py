import random
import string

num1, num2 = map(int, input("복권번호 두 개를 입력하세요 (예: 3 7): ").split())
#num1, num2 = map(int, input("복권번호 두 개를 입력하세요 (예: 3,7): ").split(","))

#lotto=random.choices(range(10), k=2) # 복원추출, 중복가능... lotto 는 비복원

lotto = random.sample(range(10), 2) # 비복원추출, 중복불가...

print("당첨번호는", lotto, "입니다.")


if num1 in lotto and num2 in lotto :
    print("상금은 100만원입니다.")
elif num1 in lotto or num2 in lotto :
    print("상금은 50만원입니다.")
else:
    print("상금은 없습니다.")