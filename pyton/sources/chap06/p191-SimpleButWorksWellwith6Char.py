import random
import sys
import time
user_pass = input("패스워드를 6자리 입력하시오: ")
password = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j','k',
'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't','u','v',
'w', 'x', 'y', 'z','0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

start_time = time.time()  # 시작 시간 저장
for letter1 in password:
    for letter2 in password:
        for letter3 in password:
            for letter4 in password:
                for letter5 in password:
                    for letter6 in password:
                        guess = letter1+letter2+letter3+letter4+letter5+letter6
                        #print(guess)
                        if guess == user_pass:
                            print("당신의 패스워드는 "+guess)
                            
                            end_time = time.time()  # 끝 시간 저장
                            print(f"실행 시간: {end_time - start_time:.4f}초")
                            sys.exit()
