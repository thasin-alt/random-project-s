n1 = float(input()) 
n2 = float(input()) 
op = input() 
result = 0
if op == "+":
    result = n1 + n2
elif op == "-":
    result = n1 - n2
elif op == "*":
    result = n1 * n2
elif op == "/":
    result = n1 / n2

print(f"result = {result}")