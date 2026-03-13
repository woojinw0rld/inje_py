# import random

# # 사용할 문자 지정 (영문 소문자, 대문자, 숫자, 특수문자(구두점) 포함 가능)
# characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
# # 비밀번호 길이 설정
# password_length = 11 # 원하는 길이로 변경 가능
# # 랜덤하게 비밀번호 생성
# password = "".join(random.choices(characters, k=password_length))
# print("생성된 패스워드:", password)

#--------------------------------------------------------------------
import random
import string

# 사용할 문자 지정 (영문 소문자, 대문자, 숫자, 특수문자(구두점) 포함)
characters = string.ascii_letters + string.digits + string.punctuation
#characters = string.ascii_lowercase  # 소문자
#characters = string.ascii_uppercase  # 대문자
# 비밀번호 길이 설정
password_length = 11  

# 랜덤하게 비밀번호 생성
password = "".join(random.choices(characters, k=password_length))

print("생성된 패스워드:", password)

