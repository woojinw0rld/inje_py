import random
import string
lotto = random.sample(range(1,46),6)

user = list(map(int, input("6개의 로또 번호 입력: ").split()))

match_count = 0

for i in user:
    if i in lotto:
        match_count+=1

print("\n당첨 번호는", lotto)

if match_count == 6:
    print("1등")
elif match_count == 5:
    print("2등")
elif match_count == 4:
    print("3등")
elif match_count == 3:
    print("4등")
elif match_count == 2:
    print("5등")
else:
    print("꽝")    