x=input()

# print true is all characters are lower case
# print True if all the characters are upper case
# print True if the string follows the rules of title (all the words have starting letter in capital)

x=input()
if str.lower(x):
    print(True)
elif str.upper(x):
    print(True)
else:
    str.title(x)
    print(True)
      