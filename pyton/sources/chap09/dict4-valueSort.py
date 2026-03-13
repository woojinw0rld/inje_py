phone_book = {'홍길동': '1234', '이순신': '1237', '강감찬': '1236'}

# for key in sorted(phone_book.items(), key=lambda x: x[0]):
# 	print(key, phone_book[key]) 
# 	# Error key는 k, v by items()'s return

for key, value in sorted(phone_book.items(), key=lambda x: x[0]):
	print(key, phone_book[key]) 
print()

print(sorted(phone_book.items(), key=lambda x: x[0]))  #tuple 형식의 리스트

# phone_book2에 phone_book의 정렬된 데이터를 저장하는 방법

phone_book2={}
for k,v in sorted(phone_book.items(), key=lambda x: x[0]):
	phone_book2[k]=v
	print(k, phone_book2[k])
print(phone_book2)
print()

# phone_book3에 phone_book의 정렬된 데이터를 저장하는 더 간단한 방법 -- dictionary comprehension (딕셔너리 내포)

phone_book2 = {k: v for k, v in sorted(phone_book.items(), key=lambda x: x[0])}
print(phone_book2)
print()

#  참고 -- list comprehension 
sorted_list = [(k, v) for k, v in sorted(phone_book.items())]  # line : 6 과 결과 동일 
print(sorted_list)
print()

