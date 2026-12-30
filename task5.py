numbers=[]
n=int(input("enter maximum numbers:"))
count=int(input("how many numbers you want to enter:"))

for i in range(count):
    num=int(input("enter number"))
    numbers.append(num)
print("missing numbers:")
for i in range(1,n+1):
    if i not in numbers:
        print(i,end="")