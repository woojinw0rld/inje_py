phone_book = {'홍길동': '1234', '이순신': '1235', '강감찬': '1236'}
for key in sorted(phone_book.keys()):
	print(key, phone_book[key])

phone_book.pop("홍길동")
print(phone_book)
print(phone_book.items())

print(list(phone_book.items()))

a=list(phone_book.items())
print(a[0])
print(a[1][1])

phone_book.clear()
print(phone_book)