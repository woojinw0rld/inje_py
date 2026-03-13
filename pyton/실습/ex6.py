lista = []
n = int(input("정수를 입력하시오: "))
lista.append(n)
n = int(input("정수를 입력하시오: "))
lista.append(n)
n = int(input("정수를 입력하시오: "))
lista.append(n)
sum = 0
sum = lista[0] + lista[1] + lista[2]
print("리스트 = ", lista)
print("리스트 숫자들의 합 = ", sum)
input()