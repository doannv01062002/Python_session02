firstNumber  = int(input("Enter first number: "))
secondNumber = int(input("Enter second number: "))

print(f"The sum is: {firstNumber + secondNumber}")
print(f"The difference is: {firstNumber - secondNumber}")
print(f"The product is: {firstNumber * secondNumber}")
print(f"The quotient is: {firstNumber / secondNumber}")
print(f"The integer quotient is: {firstNumber // secondNumber}")
print(f"The remainder is: {firstNumber % secondNumber}")
print(f"The first number raised to the power of the second number is: {firstNumber ** secondNumber}")


def add(a: int, b: int) -> int:
	return a + b

print(add("5", "4"))