phone_book = {'홍길동': '1234', '이순신': '1235', '강감찬': '1236'}  # 문자열 key
print(phone_book["강감찬"])
phone_book["강감찬"] = '9999'
print(phone_book["강감찬"])


phone_book2 = {1: 1234, 2: 5.45, 3:'문자열', 4 : phone_book}  # 정수 key <-- 리스트와 별차이 없다
print(phone_book2) 
print(phone_book2.values())
print(phone_book2[3]) 

