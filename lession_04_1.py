number = int(input("Please enter a number  "))

count = 1
odd_count = 0
even_count = 0

while count <= number:

    if count % 2 != 0:
        print(f"{count} is odd ")
        odd_count += 1

    else:
        print(f"{count} is even ")
        even_count += 1
    
    count += 1

print(f"Total number of odd numbers is {odd_count}")
print(f"Total number of even number is {even_count}")