employee={
    "rahul":10000,
    "prem":20000,
    "ashok":32000,
    "priya":70000
}
highest=max(employee,key=employee.get)
low=min(employee,key=employee.get)
total=0

for salary in employee.values():
    total=total+salary

avg=total/len(employee)

print("highest paid emploee",highest)
print("highest salary:",employee[highest])

print("lowest paid employee",low)
print("lowest paid salary :",employee[low])

print("average salary:",avg)