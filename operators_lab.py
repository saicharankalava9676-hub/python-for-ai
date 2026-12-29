first_name = "Anu"
last_name = "Rao"
course = "Python for AI"

print(f"Fullname: {first_name} {last_name}")
print(len(first_name + last_name))

course_fee = 12000
discount_percent = 10
tax_percent = 18

Discount = course_fee * discount_percent / 100
Tax = course_fee * tax_percent / 100

print(f"Course Fee: {course_fee}")
print(f"After Discount: {course_fee - (course_fee * discount_percent / 100)}")
print(f"After Tax: {course_fee - (course_fee * discount_percent / 100) + (course_fee - (course_fee * discount_percent / 100)) * tax_percent / 100}")

print(f"After Discount and Tax: {course_fee - (course_fee * discount_percent / 100) + (course_fee - (course_fee * discount_percent / 100)) * tax_percent / 100}")







age = 25
score = 85.5

#age = int(input("Enter age: "))
#score = int(input("Enter score"))

if age >= 18 and score >= 80:
    print("Eligible for the course")
elif age <= 18 and score <= 80:
    print("Not Eligible for course")


print(True and True)
print(True and False)
print(False or True)
print(False or False)
print(not True)
print(not False)    



name = "Sai"
practice_score = 50
print(practice_score)

practice_score += 10
print(practice_score)

practice_score *= 2
print(practice_score)

print("Name is:",name,"Practice Score =",practice_score )
print(f"Name is {name} and practice score is {practice_score +1}")