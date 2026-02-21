x ="yes"
while x.lower()=='yes':
 print("Smart Caluculator")

 n1=int(input("Enter the first no."))
 n2=int(input("Enter the second no."))

 operation=(input("Choose an operation: +,-,*,/,^,"))

 if operation == "+":
    result = n1+n2
 elif operation == "-":
    result = n1-n2
 elif operation == "*":
    result = n1*n2
 elif operation == "/":
    result = n1/n2
 elif operation == "^":
    result = n1**n2
 elif operation == "%":
    result = n1%n2

 print("Result=",result)
 x = input("Do you want to try again?(Yes/No)")
 if x.lower()== "no":
    break