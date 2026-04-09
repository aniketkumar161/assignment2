a = int(input("Enter first number (a): "))
b = int(input("Enter second number (b): "))

def print_even_numbers(a, b):
    if a % 2 != 0:
        a += 1  # start from next even number

    for num in range(a, b + 1, 2):
        print(num, end=" ")


print("Even numbers between", a, "and", b, "are:")
print_even_numbers(a, b)
