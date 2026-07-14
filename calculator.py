print("SImple Calculator ")

while True: 

 num1 = float(input("\nenter first number : "))
 num2 = float(input("\nenter second number : "))

 print("\n1.To add use + ")
 print("2.To subtract use - ")
 print("3.To multiply use * ")
 print("4.To divide use / ")
 print("5.To find modulus use % ")
 print("6.To quit use q")

 operation = input("\nenter the operation (+,-,*,/,%) : ")
 
 if operation == "q":
    print("\n EXITING")
    break

 if operation == "+":
    print("Add: ",num1+num2)

 elif operation == "-":
    print("Sub: ",num1-num2)

 elif operation == "*":
    print("multiply: ",num1*num2)

 elif operation == "/":
    
    if num2 !=0:
        print("divide: ",num1/num2)

    else:
        print("\nCannot divide by zero")
 
 elif operation == "%":
    if num2 !=0:
       print("modulus: ",num1%num2)

    else:
       print("\nCannot divide by zero")

 else:
    print("\nInvalid operation")


