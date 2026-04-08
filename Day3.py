user_name="robert"
user_age=25
user_height=175.9
gender_male=True
print("-----------The TYPES are-------------")
print("name:",type(user_name))
print("age:",type(user_age))
print("height:",type(user_height))
print("gender:",type(gender_male))
print("-----------TYPE CONVERSION-----------")
number="25"
print("before conversion type :",type(number))
print("converted string :",int(number))
print("--------F-STRINGS--------------------")
name="bony"
age=20
study_place="harvard"
print(f"my name is {name} and i am {age} years old.I am studying at {study_place}.")
print("-------------INPUT TASK---------------")
dob=int(input("enter your birth year"))
age=(2026-dob)
print("your current age is :",age)