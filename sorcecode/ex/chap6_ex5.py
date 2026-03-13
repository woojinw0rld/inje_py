sum=0
while True:
    user_num=int(input("정수를 입력하세요.: "))
    if user_num == 0:
        break
    sum+=user_num
print(f"합은 {sum}입니다.")
