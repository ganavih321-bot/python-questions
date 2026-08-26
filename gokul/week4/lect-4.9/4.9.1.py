# create the below matrix A and B with python
# A = 1 2 3
#     4 5 6
#     7 8 9 
# 
# B = 1 2 1
#     6 2 3
#     4 2 1 
# 
# multiply these two matrices using for loops

dim=3

r1=[1,2,3]
r2=[4,5,6]
r3=[7,8,9]

s1=[1,2,1]
s2=[6,2,3]
s3=[4,2,1]

A=[]
A.append(r1)
A.append(r2)
A.append(r3)

B=[]
B.append(s1)
B.append(s2)
B.append(s3)


c=[[0,0,0],[0,0,0],[0,0,0,]]

#c[i][j] is the dot product of the ith row of A
#and the jth colum of B

for i in range(dim):
    for j in range(dim):
        for k in range(dim):
            c[i][j]=c[i][j]+A[i][k]*B[k][j]
print(c)