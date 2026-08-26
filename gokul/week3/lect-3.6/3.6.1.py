# take a number as input and find the sum of numbers from 1 to that number

print("Enter a number: ")
n=int(input())

ans=1
for i in range(n):
    ans=ans+i
    
print("the sum of numbers are: ",ans)