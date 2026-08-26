# take year of birth (YOB) as input,
# print the current age of the person and also print if the person is eligible to vote or not


# HINT : subtract current year from YOB

print("Enter your year of birth: ")
birth_year=int(input())

current_year=2026
age=current_year-birth_year

if age<=18:
    print("your eligible to vote!!")
else:
    print("your not eligible to vote")
   