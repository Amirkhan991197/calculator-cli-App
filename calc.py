num1 = float(input("enter first number >> "))
num2 = float(input("enter second number"))
opp =input ("operator( +,-,*,/)>> ")

if opp =="+":
    total = str(num1+num2)
elif opp =="-":
    total = str(num1-num2)
elif opp =="*":
    total = str(num1*num2)
elif opp =="/":
    total = str(num1/num2)

else:
   total =str("invalid operator")


print ("The whole operation of both the numbers result",total)