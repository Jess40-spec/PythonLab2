import math

name = ("Jessica Griffith")
age = 24
height = 5.1
favorite_color = "Blue"

height_in_cm = height*30.8

print(name)
print(age)
print(height)
print(favorite_color)

print((name), (age), (height), (favorite_color))
print(f"Hello: {name} my is {favorite_color}!")
print(f"Hello {name}, my favorite color is {favorite_color}! My age is {age} years old!")
print(f"Hello {name}, my favorite color is {favorite_color}! My age is {age:05d} years old! And my height is {height_in_cm:.2f} cm!")

print(f"""
Name: {name}
Age: {age}
Height: {height}
Favorite Color: {favorite_color}
""")
print(f"""
   Name: {name}
   Age: {age}
   Height: {height}
   Favorite Color: {favorite_color}
""")

# r = int(input("Enter a circle radius: "))
r = 5
circle_area = math.pi * math.pow(r, 2)
print(f"Circle Area with radius {r} = {circle_area:.1f}")

print(f"Square root of my age is: {math.sqrt(age)}")

print(f"sin of height: {math.sin(height)}, cos of height: {math.cos(height)}")

#Calculate the following:
#The sum of age and 5.
#The difference between height and 4.
#The product of age and height.
#The quotient of height and 2.
#The remainder of age divided by 3.
#age raised to the power of 2.
print(f"Five plus {age} is: {age + 5}")
print(f"The difference between {height} and 4 is: {height - 4:.1f}")
print(f"The product of {age} and {height} is: {age * height:.1f}")
print(f"The quotient of {height} and 2 is: {height / 2:.1f}")
print(f"The remainder of {age} divided by 3 is: {age % 3:.1f}")
print(f"{age} raised to the power of 2 is: {age ** 2:.1f}")

age_raised_to_2 = {age ** 2}
print(f"Age raised to the power of 2 {age_raised_to_2}")

temp_fahrenheit = float(input(f"{name} enter a temperature in Fahrenheit: "))
celsius = (temp_fahrenheit- 32) * 5/9.
print(f"Temp Fahrenheit {temp_fahrenheit:.1f}°F in Celsius is: {celsius}°C")