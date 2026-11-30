print("---- ABOUT ME CARD ----")

name = input("Enter your name: ")
age = input("Enter your age: ")
college = input("Enter your college name: ")
course = input("Enter your course: ")
city = input("Enter your city: ")

print("\n---- MY INTRODUCTION ----")
print("Name    :", name)
print("Age     :", age)
print("College :", college)
print("Course  :", course)
print("City    :", city)

print("\n---- UNIT CONVERTER ----")
print("1. Kilometers to Miles")
print("2. Celsius to Fahrenheit")
print("3. INR to USD")

choice = int(input("Enter your choice: "))
if choice == 1:
    km = float(input("Enter distance in kilometers: "))
    miles = km * 0.621371
    print("Distance in miles:", round(miles, 2))
elif choice == 2:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print("Temperature in Fahrenheit:", round(fahrenheit, 2))
elif choice == 3:
    inr = float(input("Enter amount in INR: "))
    usd = inr / 83
    print("Amount in USD:", round(usd, 2))
    print("(1 USD = 83 INR)")
else:
    print("Invalid choice!")
