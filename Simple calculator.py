print("SIMPLE CALCULATOR")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = input("Enter the choice (1/2/3/4): ")

try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
except ValueError:
    print("Error: Please enter the valid numbers.")
    exit()
    
if choice == "1":
    result = num1 + num2
    
elif choice == "2":
    result = num1 - num2
    
elif choice == "3":
    result = num1 * num2
    
elif choice == "4":
    if num2 == 0:
        result = "Error : Cannot divided by Zero"
    else:
        result = num1 / num2
else:
    result = "Invalid choice"
    
if isinstance(result, float) and result.is_integer():
    result = int(result)

print("Result is: ", result)
