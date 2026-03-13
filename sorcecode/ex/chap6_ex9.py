import string
import sys

password = string.ascii_lowercase+string.digits

user_password=input("password입력: 5글자: ")

for guessp1 in password:
    for guessp2 in password:
        for guessp3 in password:
            for guessp4 in password:
                for guessp5 in password:
                    guess= guessp1+guessp2+guessp3+guessp4+guessp5

                    if guess == user_password:
                        print(f"당신의 패스워드는: {guess}")
                        sys.exit()