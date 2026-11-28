number = int(input("Please enter a number  "))


count = 1

while count <= number:

        if count % 2 != 0:
            print(f"{count} is odd ")

        else:
            print(f"{count} is even ")
    
        count = count +1