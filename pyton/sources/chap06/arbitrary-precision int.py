# 파이썬에서 int가 **무제한 정밀도 (arbitrary-precision)**를 지원하는 
# 방식은 언어 설계 차원에서 특별하게 구현되어 있음

# 핵심 개념: 파이썬 int의 구현 방식
# 파이썬은 내부적으로 정수를 단순히 32비트나 64비트로 표현하지 않고, 
# 여러 개의 "digit" 블록으로 나눠서 저장. 
# 이 digit은 30비트 또는 15비트 정수의 배열처럼 동작.

# 예: 정수를 digit 배열로 저장
# 파이썬은 정수를 내부적으로 다음처럼 저장함:

# 큰 정수 = digit0 + digit1 * BASE + digit2 * BASE² + ...
# 각 digit은 BASE보다 작은 값

# BASE는 C 구현에 따라 다르지만, 예컨대 2³⁰ 또는 2¹⁵

# 이러한 방식은 마치 수학적인 다항식처럼 큰 숫자를 표현하는 데 유리함

# 실제 구현: CPython 기준
# 파이썬의 기본 구현인 CPython에서는 int는 PyLongObject라는 구조체로 구현되어 있음.

# struct {
#     Py_ssize_t ob_refcnt;
#     PyTypeObject *ob_type;
#     Py_ssize_t ob_size;  // 자릿수와 부호 (음수이면 음수 정수)
#     digit ob_digit[1];   // 실제 숫자 데이터를 담는 배열
# }
# ob_size: 자릿수 및 부호 정보 포함
# ob_digit: 정수 값을 저장하는 digit 배열
# 이 구조를 통해 정수의 크기가 커지면 ob_digit 배열의 길이를 동적으로 늘려가며 표현함.

# 아래 이런 연산도 파이썬에선 전혀 문제 없이 처리됨. 
# 내부적으로는 digit 배열을 곱셈 알고리즘(Multiprecision Arithmetic, 예: Karatsuba 등)을 통해 계산함.

a = 10 ** 100
b = 2
print(a * b)

# 20000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000


#--------------------------------------------------------------------------------------------------------

def str_to_digits(num_str):
    return [int(ch) for ch in reversed(num_str)]

def multiply_digits(a, b):
    result = [0] * (len(a) + len(b))  # 곱셈 결과를 저장할 리스트인 result의 최대 길이를 미리 확보 : 참고 arbitrary-precision int mexlen.py
    for i in range(len(a)):
        for j in range(len(b)):
            result[i + j] += a[i] * b[j]
            if result[i + j] >= 10:
                result[i + j + 1] += result[i + j] // 10
                result[i + j] %= 10
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result

def digits_to_str(digits):
    return ''.join(str(d) for d in reversed(digits))


# 예제 실행
num1 = "12345678901234567890"
num2 = "98765432109876543210"

a_digits = str_to_digits(num1)
b_digits = str_to_digits(num2)
product_digits = multiply_digits(a_digits, b_digits)
product_str = digits_to_str(product_digits)

print(f"{num1} * {num2} =\n{product_str}")
