def calculate(a,b):
    total = a * b
    average = int(total / 2)

    return average,total

grand_total, grand_average = calculate(4,5)

print("Grand Total : ",grand_total)
print("Grand Average : ", grand_average)