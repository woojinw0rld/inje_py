n=1234
sum=0
while n>0:
    digit=n%10
    print("    digit=", digit);
    sum+=digit
    n=n//10
print("Total=",sum);