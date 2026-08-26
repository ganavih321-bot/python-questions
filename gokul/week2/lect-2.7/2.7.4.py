
# write a python script for the below test case,
# Note the input will be of 5 characters long,
#improve

# testcase 1
'''
INPUT : 'gokul' 
OUTPUT : 'hplvm'
'''

# testcase 2
'''
INPUT: 'abcde'
OUTPUT: 'bcdef'
'''

# solution:

alpha="abcdefghijklmnopqrstuvwxyz"
ip="zebra"
op=""
for i in ip:
    op+=alpha[alpha.index(i)%26]
print(op)