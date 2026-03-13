import timeit

text = "hello" * 1000  # 긴 문자열 테스트

# 방법 1: 슬라이싱
print(timeit.timeit(lambda: text[::-1], number=10000))

# 방법 2: reversed() + join()
print(timeit.timeit(lambda: "".join(reversed(text)), number=10000))

# 방법 3: 루프 사용
print(timeit.timeit(lambda: "".join(text[i] for i in range(len(text)-1, -1, -1)), number=10000))

# 실행 결과 ([::-1]이 가장 빠름)
# 0.020369200000000004
# 0.312558
# 1.2811021
