
numbers=[10,25,40,15,10,50]
largest=0
second=0

for num in numbers:
    if num> largest:
        second=largest
        largest=num
    elif num>second and num !=largest:
        second=num

print("second larfest number is",second)
