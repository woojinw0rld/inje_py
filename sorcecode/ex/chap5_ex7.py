num1 = int(input("정수를 입력: "))
num2 = int(input("정수를 입력: "))
num3 = int(input("정수를 입력: "))

num_list=[num1, num2, num3]
n_max=max(num_list)
# n_max=max(num1, num2)
# n_max=max(n_max, num3)


print(n_max)

n_max=0

if num1>=num2 and num1>=num3:
    n_max=num1
elif num2>=num1 and num2>=num3:
    n_max=num2
elif num3>=num1 and num3>=num2:
    n_max=num3
print(n_max)