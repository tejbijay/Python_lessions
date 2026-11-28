name = input("Please enter your name : ")
age = int(input("Please enter age : "))


if age >= 18:
    print(f" {name}, your age is 18+ ")

else:
    print(f" {name}, you are under 18 ")

ageintenyears = age + 10

print(f"{name}, Your age after 10 years is  {ageintenyears} ")