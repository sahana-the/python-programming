#lower
original = "Hello World"
lowered = original.lower()
print("Lowercase: ", lowered)
#upper method
uppered = original.upper()
print("Uppercase: ", uppered)
#replace() method
text = "java is powerful"
updated = text.replace("java","python" )
print("After replace: ", updated)
#split() method
sentence = "python is easy to learn"
words = sentence.split()
print("split result: ", words)
#find() method
text = "learning python is fun"
position = text.find("java")
print("Found at index: ", position)
#title() method
heading = "Welcome to Python programming"
formatted = heading.title()
print("Title case:" , formatted)
#capitalize() method
msg = "hello world"
cleaned = msg.capitalize()
print("Capitalize : ", cleaned)
#startswith() method
greeting = "Hello everyone"
print(greeting.startswith("Hello"))
print(greeting.startswith("Hi"))
#endswith() method
msg = ("hello WORLD")
cleaned = msg.capitalize()
print("Title case:" ,formatted)
#count() method
sentence = "Python is easy .python is powerful.python is popular."
count = sentence.count("python")
print("total count: ", count)
#isalpha() method
name = "python3"
print(name.isalpha())
mixed = "python3"
print(mixed.isalnum())
#isdigit() method
num = "2025"
print(num.isdigit())
bad_input = "year2025"
print(bad_input.isdigit())
#isalnum() method
code = "abc123"
print(code.isalnum())
value = "abc 123"
print(value.isalnum())
#join() method
words = ["Python" , "is" , "awesomw"]
result =" ".join(words)
print(result)

