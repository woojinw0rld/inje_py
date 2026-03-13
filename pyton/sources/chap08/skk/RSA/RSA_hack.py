N=65 

# 1) 소인수 분해 : 어떤 두 소수의 곱인가?
# 어떤 수의 소수여부 판정부터 time-consuming job
# 일단 사전 리스트로 해결한다 치고...
stop = False
for p in [2,3,5,7,9,11,13,17] :
    if stop==True :  break
    for q in [2,3,5,7,9,11,13,17] :
        if (p*q==N ) : 
            stop=True
            print(p, q)
            break


# p=5, q=13
# # 2) # 비밀키 찾기 

pi_N=48 # pi_N(파이(N)) = (p-1)*(q-1) =  (5-1) * (13-1) = 4*12 = 48
e = 5   # (알고있는 공개키)  
for d in range(10000) :
    if((e*d) % pi_N == 1) : break

print(d)
