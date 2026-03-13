# count = 1
# sum = 0
# while count <= 10 :
# 	sum = sum + count
# 	count = count + 1
# print("합계는", sum)
# input()

num = int(input("팩토리얼계산: "))
count =1 
fact = 1
while count<=num:
    fact *=count 
    count+=1
    
print(fact)

fact = 1

for i in range(1, num+1, 1):
    fact *=i
print(fact)