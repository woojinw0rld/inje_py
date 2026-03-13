import random

# 등수 통계를 리스트로 저장 [1등, 2등, 3등, 4등, 5등, 꽝]
stats = [0, 0, 0, 0, 0, 0]

# 당첨 등수별 상금
prizes = [2_040_000_000, 406_000_000, 1_260_000, 50_000, 5_000, 0] # lotto 통계.hwp 참고

# 시뮬레이션 tries
tries=10000
for _ in range(tries):
    user = random.sample(range(1, 46), 6)
    lotto = random.sample(range(1, 46), 6)
    bonus = random.choice([n for n in range(1, 46) if n not in lotto])  # bonus.py 참고

    match_count = sum(num in lotto for num in user)
    has_bonus = bonus in user

    if match_count == 6:
        stats[0] += 1  # 1등
    elif match_count == 5 and has_bonus:
        stats[1] += 1  # 2등
    elif match_count == 5:
        stats[2] += 1  # 3등
    elif match_count == 4:
        stats[3] += 1  # 4등
    elif match_count == 3:
        stats[4] += 1  # 5등
    else:
        stats[5] += 1  # 꽝

# 출력
labels = ["1등", "2등", "3등", "4등", "5등", "꽝"]


print(f"\n로또 시뮬레이션 결과: {tries:,} 회- {tries//52:,} 년")
for i in range(6):
    print(f"{labels[i]}: {stats[i]}회")

# 기대값 계산
total_prize = sum(stats[i] * prizes[i] for i in range(6)) # 꽝은 안해도 됨...
expected_value = total_prize / tries

print(f"\n총 상금 합계: {total_prize:,}원")
print(f"1회당 기대값: {expected_value:,.2f}원")
