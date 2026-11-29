def student(name="Bijay", age=30): # incase default ra non-default
    #parameters duitai xan vane, jahile pani non-default parameters
    #  agadi hunu parxa natra syntax-error aaunxa. thats the rule
    print(f"Name: {name}")
    print(f"Age; {age}")

student()
student("ram")
student("hari",25)
student("shyam",age = 30)
#student(age = 35,"sita") not valid because positional arguments, 
# keyword arguments vanda agadi aaunu parxa