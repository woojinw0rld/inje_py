import random
lotto = random.sample(range(1, 46), 6)
#bonus = random.choice([n for n in range(1, 46) if n not in lotto])

bonus = random.choice(list(set(range(1, 46)) - set(lotto)))

print("lotto : ", lotto)
print("bonus : ", bonus)


""" import random
lotto = random.sample(range(1, 46), 6)
print("lotto : ", sorted(lotto))

candidates_bonus=[]
for n in range(1, 46) :
    if n not in lotto : 
        candidates_bonus.append(n)
bonus = random.choice(candidates_bonus)

print("candidates_bonus : ", candidates_bonus)
print("bonus : ", bonus)
 """



