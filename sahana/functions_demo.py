#Basic function
def greet():
    print("welcome to python programming")
greet()
greet()
greet()
# 2.greeting with name
def greet_user(name):
    print("hello " ,name)
greet_user("sahana")
greet_user("muthu")
greet_user("jaanu")
# 3.squaring function
def square(num):
    return num*num
result=square(6)
print("square" ,result)
print(square(10))
print(square(100))
# Maximum of two numbers
def get_max(a,b):
    if a>b:
        return a
    else:
        return b
max_value = get_max(10,5)
print("Maximum:" ,max_value)
#calling function inside a loop
def greet_user(name):
    print("hello " + name + "!")
names = ["jero" ,"vani" ,"keerthu"]
for name in names:
    greet_user(name)
#functions with default values
def greet_default(name = "Guest"):
    print("hello" ,name)
greet_default()
greet_default("sahana")


