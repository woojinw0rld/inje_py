
n = int(input("정수를 입력하시오: "))  
fact = 1
for i in range(1, n+1):		
	fact = fact * i
	print(i, "!은", fact, "이다.")


# python 정수제한 4300 digits
# 1558! 까지 계산가능