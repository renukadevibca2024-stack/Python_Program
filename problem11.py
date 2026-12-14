Num = int(input("Enter the Number:"))
Fact = 1
for i in range(1, Num + 1):
    Fact = Fact*i

for i in range(1, Num+1):
    if i ==Num:
     print(i, end="")
    else:
        print(i, end="*")

print("=", Fact)
