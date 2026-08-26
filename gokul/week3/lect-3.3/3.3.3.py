# find the factorial of a number using while loop, take number n as input

n=int(input("Enter a number: "))
factorial=1
while(n>0):
    factorial*=n
    n-=1
print("Factorial of the given number is:", factorial)



# another way :

print("Enter a number: ")
n=int(input())

i=1
answer=1
while(i<=n):
    answer=answer*1
    i=i+1
print(answer)