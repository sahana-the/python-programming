name=input("Enter your name:")
print("hello," + name +  "!")
age = int(input("Enter your age:"))
print("you will be" , age+1, "years old next year")
price = float(input("Enter your price:"))
discount = price*0.1
print("Discount:" ,discount)
answer = input("Are you a student? Yes or No")
is_student = answer == "Yes"
if is_student:
    print("Welcome student")
else:
    print("welcome guest")
