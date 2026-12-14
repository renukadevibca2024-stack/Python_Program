number = [10,15,20,25,30,35]
even=[]
odd=[]
for num in number:
    if num%2==0:
        even.append(num)
    else:
        odd.append(num)
print("Even number:", even)
print("Odd number:", odd)
