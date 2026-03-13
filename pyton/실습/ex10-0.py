import random

characters = "abcdefghijklmnopqrstuvwxyz"
digits = "0123456789"
password = random.choice(characters+digits)
password = password + random.choice(characters+digits)
password = password + random.choice(characters+digits)

print("생성된 패스워드: ", password)