# L1.12: More on Strings
-  https://youtu.be/e45MVXwya7A

1. what will be the output?
    ```
    s='good'
    print(s*5)
    print(s[0]*5)
    ```
    goodgoodgoodgoodgood
    ggggg

1. what will be the output?
    ```
    s='india'
    print(x=='india')
    print(x=='India')
    print(x=="India")
    ```
    true
    false
    false

1. what will be the output?
    ```
    print('apple'>'one')
    print('four'<'ten')
    print('ab'<'az')
    print('abcde'<'abcdef')
    ```
    false
    true
    true
    true

1. what is lexicographic order?
    
    Lexicographic order (also called dictionary order) is a way of ordering sequences, such as words, strings, or lists, by comparing their elements from left to right.

1. predict output
    ```
    s=python
    print(s[0 ])  p
    print(s[-1])  n
    print(s[-2])  o
    print(s[-3])  h
    print(s[-4])  t
    print(s[-5])  y
    print(s[-6])  p
    print(s[-7])  index error
    print(s[100])  index error

    ```


1. how to figure out length of a string?
    
    x=[1,2,3,4,5,6,]
    print(len(x))

1. let x store the value of length of the string, what will be the output?, replace LINE-2 with correct code block and predict the output
    ```
    a="gokul
    x=LINE-2
    print(a[x])
    ```
   a="gokul"
   x=len(a)
   print(a[x-1])