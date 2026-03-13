import time
year = 1970
month = 1
day = 1
n=int(time.time()/60/60/24)
  # 윤년, 그레고리력 근거하여 구함
def leapyear(y):
      # 4의 배수이며 100의 배수가 아닐 때 and 400의 배수일 때
      if ((y%4 == 0 and y%100 !=0) or y % 400 == 0):
          return True
      else:
          return False

def invalidDay(y,m,d):
      num = 31
      if m in [4,6,9,11]:  # 4,6,9,11월은 30일
          num = 30
      if m == 2:  # 2월은 윤년 판별에 따라 29일 28일로 나눈다.
          if leapyear(year):
              num = 29
          else:
              num = 28
      if d > num :
          return True
      else:
          return False

for _ in range(n):
      day += 1
      if (invalidDay(year, month, day)):
          day = 1
          month += 1
          if (month > 12):
              month = 1
              year += 1

print(year, month, day)