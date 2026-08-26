# write a python code where you will take an input number k and a string s.
# you have to move the string by k characters to the right
#improve
# TestCase 1
'''
INPUT:
    s='abcdefg'
    k=2

OUTPUT: 'cdefghi`
'''

# TestCase 2
'''
INPUT:
    s='chennai'
    k=20
OUTPUT:
    'wbyhhuc'
'''


alpha="abcdefghijklmnopqrstuvwxyz"

ip="chennai"
k=20
op=""
for i in ip:
    op+=alpha[(alpha.index(i)+k)%26]
print(op)