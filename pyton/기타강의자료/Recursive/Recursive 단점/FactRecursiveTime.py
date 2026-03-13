def factorial_for(n):
    if n == 1:
        return 1
    answer = 1
    for i in range(1, n+1):
        answer = answer * i
    return answer
# 2. factorial function using the 'recursion'
def factorial_recursion(n):
    if n == 10:
        return 1
    else:
        return n * factorial_recursion(n-1)
# factorial_for vs. factorial_recursion
from timeit import *
t1 = Timer("factorial_for(100)", "from __main__ import factorial_for")
t2 = Timer("factorial_recursion(100)", "from __main__ import factorial_recursion")
print("factorial_for(100) * 1,000 times : ", t1.timeit(number = 1000), "seconds")
print("factorial_recursion(100) * 1,000 times ", t2.timeit(number = 1000), "seconds")
# factorial_for(100) * 1,000 times : 0.017826356 seconds
# factorial_recursion(100) * 1,000 times 0.043898705999999996 second