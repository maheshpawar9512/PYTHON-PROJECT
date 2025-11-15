# 1. Create simple variables
name = "Mahesh"
age = 22
city = "Pune"
print(name)
print(age)
print(city)
print(f"My name is {name}, I am {age} years old, and I live in {city}.")

# 2. Different data types
num_int = 10
num_float = 3.14
text = "Hello"
flag = True

print(num_int, type(num_int))
print(num_float, type(num_float))
print(text, type(text))
print(flag, type(flag))


# 3. Multiple assignments
x, y, z = 5, 10, 15
print(x, y, z)


# 4. Swapping variables
a, b = 7, 9
# Method 1: Using third variable
temp = a
a = b
b = temp
print("After swap:", a, b)

# Method 2: Without third variable
a, b = b, a
print("After swap again:", a, b)


# 5. Check valid/invalid variable names
_num = 5      # valid
# 2num = 10   #  invalid: cannot start with a number
# num@data = 20  #  invalid: cannot contain special characters

# 6. User input
# Uncomment to test interactively
# name = input("Enter your name: ")
# age = input("Enter your age: ")
# food = input("Enter your favorite food: ")
# print(f"My name is {name}, I am {age} years old, and I love {food}.")


# 7. Simple calculator
a, b = 20, 5
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)


# 8. Geometry basics
length, width = 10, 5
area_rect = length * width
perimeter_rect = 2 * (length + width)
print("Rectangle area:", area_rect)
print("Rectangle perimeter:", perimeter_rect)

radius = 7
area_circle = 3.14 * radius ** 2
circumference = 2 * 3.14 * radius
print("Circle area:", area_circle)
print("Circle circumference:", circumference)


# 9. Temperature converter
celsius = 37
fahrenheit = (celsius * 9/5) + 32
print(celsius, "C =", fahrenheit, "F")

f = 98.6
c = (f - 32) * 5/9
print(f, "F =", c, "C")


# 10. Update variable values
count = 0
for i in range(5):  # repeat 5 times
    count += 5
    print("Count =", count)


# 11. Salary increment
salary = 30000
new_salary = salary + (salary * 0.15)
print("Updated Salary:", new_salary)


# 12. String operations
sentence = "Python is amazing"
print("Length:", len(sentence))
print("First character:", sentence[0])
print("Last character:", sentence[-1])
print("Uppercase:", sentence.upper())
print("Lowercase:", sentence.lower())


# 13. Shopping bill
p1, p2, p3 = 100, 200, 300
total = p1 + p2 + p3
gst = total * 0.18
final_bill = total + gst
print("Final bill with GST:", final_bill)


# 14. Swap three variables circularly
a, b, c = 1, 2, 3
a, b, c = b, c, a
print("a =", a, "b =", b, "c =", c)


# 15. Bank balance
balance = 5000
balance -= 1000  # shopping
balance += 2000  # salary
print("Final balance:", balance)


# 16. Student marksheet
m1, m2, m3, m4, m5 = 80, 75, 90, 85, 70
total = m1 + m2 + m3 + m4 + m5
average = total / 5
percentage = (total / 500) * 100
print("Total:", total)
print("Average:", average)
print("Percentage:", percentage, "%")


# 17. Simple interest
P, R, T = 1000, 5, 2
SI = (P * R * T) / 100
print("Simple Interest =", SI)


# 18. BMI Calculator
weight = 70
height = 1.75
BMI = weight / (height ** 2)
print("BMI =", BMI)

# 19. Age in days
age_years = 22
days = age_years * 365
print("Age in days =", days)


# 20. Currency converter
inr = 8300
usd = inr / 83
print(inr, "INR =", usd, "USD")

