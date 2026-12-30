numbers=[10,20,10,30,20,40,50,30]
result =[]
for num in numbers:
    if num not in  result:
        result.append(num)
print("orignal list:",numbers)
print("after removing duplicates:",result)