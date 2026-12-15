num = [5, 8, 2, 8, 10, 3]

largest=num[0]
second=num[0]

for n in num:
    if n > largest:
        second = largest
        largest = n
    elif n > second and n != largest:
        second = n
print("The second largest number is:", second)