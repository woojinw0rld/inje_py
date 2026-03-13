import random
import string

characters = string.ascii_letters + string.digits + string.punctuation
password_length = 11  

password = "".join(random.choices(characters, k=password_length))

print("생성된 패스워드:", password)

characters = "abcdefghijklmnopqrstuvwxyz"
digits = "0123456789"
str11 =characters+digits
password = "".join(random.choices(str11, k=3))

# password = password + random.choice(characters+digits)
# password = password + random.choice(characters+digits)

print("생성된 패스워드: ", password)