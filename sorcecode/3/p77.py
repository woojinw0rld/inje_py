# p77.py
sec = 1000
min = sec//60
remainder = sec%60
print(min, "분", remainder, "초" )

import time
sec = time.time()  # int(time.time())
print(sec)
min = sec//60
remainder = sec%60
print(min, "분", remainder, "초" )

# 1710751969.8545449
# 28512532.0 분 49.85454487800598 초