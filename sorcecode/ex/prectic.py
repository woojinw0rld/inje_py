import random

userN = list(map(int , input("번호입력: ").split(',')))

print(userN)

gameN = random.sample(range(1,10),6)
count =0
print(gameN)
for n in userN:
    if n in gameN:
        count+=1

print(count)