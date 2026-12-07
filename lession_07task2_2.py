numbers = [10,20,30,40,50,60,70,80,90]

def calculate_total():

    count = 0

    for number in numbers:
        count += number

    return count , len(numbers)

def calculate_average():

    addition , total_number = calculate_total()

    average = addition / total_number

    return average

addition , total_number = calculate_total()
average = calculate_average()

print(f"The total is : {addition}")
print(f"The numbers in the list is {total_number}")
print(f"The average is : {average}")
