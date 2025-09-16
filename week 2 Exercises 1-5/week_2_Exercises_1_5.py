print("-Excersise 1")
name = "Grace"
age = 25
height = 5.5
x = name
y = age
z = height
print(x)
print(y)
print(z)
print(f"My name is {x}, I am {y} years old and my height is {z}")

print("-Excersise 2")
length = 5
width = 3
l = length
w = width
area = length + width
print(f"{l} + {w} = {area}")
print(f"The area of a rectangle with length {l} and width {w} is {area}")

print("-Exercise 3")
color = input(f"What is your favorite color?")
number = input(f"What is your favorite number?")
print(f"Your favorite color is {color} and your favorite number is {number}")

print("-Exercise 4")
temp_input = input(f"What is the temperature in Farenheit?")
temperature = float(temp_input) 
print(f"The temperature in Celsius is {(temperature - 32) * 5/9}")

print("-Exercise 5")
digit = input(f"Guess a number...")
digit2 = input(f"Guess a second number! :)")
total = int(digit) + int(digit2)
print(f"The sum of {digit} and {digit2} is {total}")
print(f"The difference of {digit} and {digit2} is {int(digit) - int(digit2)}")
print(f"The product of {digit} and {digit2} is {int(digit) * int(digit2)}")


