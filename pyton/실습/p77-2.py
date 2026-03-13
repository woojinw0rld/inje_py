# p77.py
""" sec = 1000
min = sec//60
remainder = sec%60
print(min, "분", remainder, "초" )

import time
cur_sec = time.time()  # int(time.time())
print(cur_sec)
min = cur_sec//60
remainder = cur_sec%60
print(min, "분", remainder, "초" )
 """
# p77-2.py
import time
cur_sec = int(time.time())
print(cur_sec)
cur_sec=cur_sec+3600*9
sec = cur_sec%60
min = cur_sec//60%60
hour= cur_sec//(60*60)%24  #괄호 생략시 문제 발생

days= cur_sec//(60*60*24)
print(days, "일", hour, "시", min, "분", sec, "초" )

# 1742722111
# 20170 일 18 시 28 분 31 초