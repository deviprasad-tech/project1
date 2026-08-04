num1=int(input("Enter The Value Of Num1: "))
num2=int(input("Enter The Value Of Num2: "))
operator=(input("Enter The Operator (+,-,*,/,%): "))
if operator=="+":
    print("The Sum Of Num1 And Num2 Is: ",num1+num2)
elif operator=="-":
    print("The Difference Of Num1 And Num2 Is: ",num1-num2)
elif operator=="*":
    print("The Product Of Num1 And Num2 Is: ",num1*num2)
elif operator=="/":
    print("The Division Of Num1 And Num2 Is: ",num1/num2)
elif operator=="%":
    print("The Modulo Of Num1 And Num2 Is: ",num1%num2)
else:
    print("Invalid Operator")