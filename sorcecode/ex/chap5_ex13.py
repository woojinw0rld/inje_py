import random

rock = ["가위","바위","보"]
rand = random.choice(rock)

user = input("가위바위보: ")
print("컴퓨터", rand)

if user == rand:
    print("비겼습니다.")
elif (user == "보" and rand == "바위") or (user == "바위" and rand == "가위") or (user == "가위" and rand == "보"):
    print("이겼습니다.")
else:
    print("졌습니다.")