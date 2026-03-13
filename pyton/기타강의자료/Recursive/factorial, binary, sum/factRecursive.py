import sys 
# sys.setrecursionlimit(2000) # 설정 없다면 998까지 가능 
# 1998 까지 가능-cannyEdge...py

def factorial_recursion(n):
    if n == 1: # or n == 0:
        return 1
    else:
        return n * factorial_recursion(n-1)
    
# 기본 998 까지 가능
print(factorial_recursion(999)) 
