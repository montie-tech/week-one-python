num1=int(input("Enter a number:"))
num2=int(input("Enter a number:"))

op=input("Operator: ") 


if op=="+":
    print(num1+num2)
elif op=="-":
    print(num1-num2)
elif op=="*":
    print(num1*num2)
elif op=="/":
    print(num1/num2)
else :
    print("Invalid Operator")