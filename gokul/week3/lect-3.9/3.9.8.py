# what will be the output of the below code?
for i in range(5):
    print(i, end=' ')

# output:  0 1 2 3 4
    
for i in range(5):
   print(i, a=' ')

#output: type error


for i in range(5):
    print(i, end=3)

#output: typeerror : end must be none or str not int