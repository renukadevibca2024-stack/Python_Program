Num =int(input("Enter a  number:"))
if Num <=1:
    print("Not Prime Number")
else:
    for i in range(2, Num):
      if Num%i==0:
        print("Not Prime Number")
        break
    else:
        print("Prime Number")
