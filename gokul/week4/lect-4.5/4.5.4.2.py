# what is the difference between the two codes

l=[1,4,2,6,3]
for i in l:
    print(i)


for i in range(len(l)):
    print(l[i])

#output:
1
4
2
6
3
1
4
2
6
3

# for the first code every element acts as i
# for the secound code it is printing as the index value of 
#  all the elements present in the list