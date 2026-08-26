## write a code for the below test cases

# print until you find @ in the string, using break statement
# TestCase 1
INPUT="abcd@gmail.com"
# OUTPUT:
'''
a
b
c
d
'''

email=input()
for c in email:
    if (c=='@'):
        break
    print(c)