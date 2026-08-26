# L1.5: Variables and Input Statement
- https://youtu.be/ruQb8jzkGyQ

1. what will be the datatype of 'n'?

    ```
    n=input()
    ```
    <class 'str'>

1. Identify and fix the error so that output is 9, give 3 as input
    ```
    n=input()
    print(n*n)
    ```
n=int(input())
print(n*n)
#output: 9

1. if i give 'gokul' as input, what will be the output?
    ```
    n=input()
    print("HEllo",n)
    ```
Hello gokul

1. what is the difference between the below two line?
    ```
    n=input()
    n=int(input())
    ```
#the first line is to print str
#the second line is to print integer

1. write a code that will take your name as input and print the below
    ```
    hello, Gokul , How are you?
    ```
n=input()
print("'hello',n,'how are you?'")

1. what wil be the value of n at the end of execution
    ```
    n=str(input())
    print("Which placre are you in?")
    n=str(input())
    print("Hello",n,"How is the weather in ,n )
    ```
    nameerror

1. what wil be the value of n at the end of execution
    ```
    n=str(input())
    print("Which placre are you in?")
    n=str(input())
    print("Hello",n,"How is the weather in ,p )
    ```
Name Error

1. take 'sathy' as input, and print the below line
    ```
    how is the weather in sathy?
    ```
    NOTE : no space between 'sathy' and '?'

print("how is the weather in sathy?")
    