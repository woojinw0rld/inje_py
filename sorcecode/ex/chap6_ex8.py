import time

start = time.time()
input("엔터를 눌러보세요: ")
end = time.time()

reaction_time = int(end - start)  # 정수형으로 변환

if reaction_time == 30:
    print("wow! 정확합니다!")
elif reaction_time >30:
    print(f"{reaction_time-30}초가 오버했어요!")
elif reaction_time <30:
    print(f"{30-reaction_time}초가 부족했어요!")