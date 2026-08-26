# L2.3: Variables Revisited: Dynamic Typing
- https://youtu.be/2OFZY77eOjw

1. predict the output
    ```
    a=10
    print(type(a))
    a="India"
    print(type(a))
    a=a+a
    print(a)
    ```
    <class 'int'>
    <class 'str'>
    IndiaIndia

1. what is dynamic typing? 

Dynamic typing means that in Python, you don't need to declare the data type of a variable. Python automatically determines the type based on the value you assign.

1. guess the output
    ```
    n=10
    print(type(n))
    print(n)
    n=n/2
    print(type(n))
    print(n)

    <class 'int'>
    10
    <class 'int'>
    5