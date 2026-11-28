name = input("Please enter name: ")
age = int(input("Please enter age: "))


if age == 18:
    print("Your age is 18")

elif age > 18:
    print("Your age is over 18")

else:
    print("Your age is below 18")

agefive = age + 5
print(f"{name}, age after 5 years is {agefive}")