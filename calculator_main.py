while True:
 a = int(input("enter first number: "))
 operator = input("enter the operator(+,-,*,/): ")
 b = int(input("enter second number: "))
 if operator == '+':
  print("addition:",a+b)
  break
 elif operator == '-':
  print("subtraction:",a-b)
  break
 elif operator == '*':
  print("multiplication:",a*b)
  break
 elif operator == '/':
  print("divition:",a/b)
  break
 else:
  print("invalid operator")