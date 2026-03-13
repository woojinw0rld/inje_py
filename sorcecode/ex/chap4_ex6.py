numlist=[]
# num=int(input("정수입력: "))
numlist.append(int(input("정수: ")))
num=int(input("정수입력: "))
numlist.append(num)
num=int(input("정수입력: "))
numlist.append(num)
sum=numlist[0]+numlist[1]+numlist[2]
print("리스트: ",numlist)
print("리스트 합: ",sum)