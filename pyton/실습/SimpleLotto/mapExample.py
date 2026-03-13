input_str = "10 20 30"
nums = map(int, input_str.split())
print(nums)
nums = list(map(int, input_str.split()))
print(nums)  # [10, 20, 30]

# map()은 반복 가능한(iterable) 자료형의 요소들을 함수에 하나씩 넣어서 결과를 반환하는 내장 함수

# map()은 "여러 개의 값에 같은 함수를 한 번에 적용"할 때 유용
# 결과는 map 객체, 따라서 list()나 tuple()로 변환해서 사용

words = ["hello", "world"]
upper_words = list(map(str.upper, words))
print(upper_words)  # ['HELLO', 'WORLD']