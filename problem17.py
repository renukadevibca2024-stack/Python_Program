numbers=[10,20,20,30,10,30]
new_list=[]
for num in numbers:
    if num not in new_list:
        new_list.append(num)
print("list without duplicats:", new_list)
