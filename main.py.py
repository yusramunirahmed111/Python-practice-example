# 1. PRINTING & VARIABLES
print("🔹 Example 1: Printing & Variables")

name = "Tani"
age = 20
print("Hello,", name)
print("Your age is:", age)
print("-" * 40)


# 2. USER INPUT
print("🔹 Example 2: User Input")

# Uncomment these lines to test input
# user_name = input("Enter your name: ")
# print("Welcome,", user_name)
print("-" * 40)


# 3. IF / ELSE CONDITIONS
print("🔹 Example 3: If / Else")

number = 15
if number > 10:
    print(number, "is greater than 10")
else:
    print(number, "is not greater than 10")
print("-" * 40)


# 4. LOOPS (FOR LOOP)
print("🔹 Example 4: For Loop")

for i in range(1, 6):
    print("Counting:", i)
print("-" * 40)


# 5. WHILE LOOP
print("🔹 Example 5: While Loop")

count = 3
while count > 0:
    print("Countdown:", count)
    count -= 1
print("Blast off!")
print("-" * 40)


# 6. FUNCTIONS
print("🔹 Example 6: Functions")

def greet(person):
    return f"Hello, {person}!"

print(greet("Tani"))
print(greet("ChatGPT"))
print("-" * 40)


# 7. LISTS
print("🔹 Example 7: Lists")

fruits = ["apple", "banana", "mango"]
print("First fruit:", fruits[0])

for fruit in fruits:
    print("Fruit:", fruit)
print("-" * 40)


# 8. DICTIONARIES
print("🔹 Example 8: Dictionaries")

student = {
    "name": "Tani",
    "class": "BA",
    "subject": "English"
}

print("Student name:", student["name"])
print("Keys:", student.keys())
print("Values:", student.values())
print("-" * 40)


# 9. OOP – CLASSES
print("🔹 Example 9: Classes & Objects")

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def full_name(self):
        return f"{self.brand} {self.model}"

car1 = Car("Toyota", "Corolla")
print("Car:", car1.full_name())
print("-" * 40)


# 10. FILE HANDLING
print("🔹 Example 10: File Handling")

text_to_write = "Hello from Python file handling!"
with open("output.txt", "w") as file:
    file.write(text_to_write)

print("✔ A file named 'output.txt' has been created.")
print("-" * 40)
