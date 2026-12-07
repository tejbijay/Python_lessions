numbers = [10,20,30,40,50,1234,1234,54,345,6,7,6,4,23,4,6,76,7,7,5,3,3,2,2,2,3,4,6,7,65,4,2]
numbers2 = [100,200,300]
def calculate_total(numbers):

    count = 0
    for number in numbers:
        count += number
    return count,len(numbers)

def calculate_average(numbers):
    total, number_of_items = calculate_total(numbers)
    average = total / number_of_items
    return average

#total,number_of_items =calculate_total(numbers)
print(calculate_average(numbers))
print(calculate_average(numbers2))

'''
print(f"Total addition of all numbers in the list is : {total}")
print(f"Total number of items in list is : {number_of_items}")
print(f"Total average of these numbers is : {calculate_average(numbers)}")
'''
