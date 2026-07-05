print("Type 2 numbers:")
num1 = int(input("Number 1:"))
num2 = int(input("Number 2:"))
operation = input("choose(+, -, *, /):")

if operation == "+":
        answer = num1 + num2
        print("result:", answer)
elif operation == "-":
        answer = num1 - num2
        print("result:", answer)
elif operation == "*":
        answer = num1 * num2
        print("result:", answer)
elif operation == "/":
        answer = num1 / num2
        print("result", answer)
else:
        print("invalid operation")