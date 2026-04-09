n = int(input("Enter a number: "))
def print_digits(n):
   
    if n == 0:
        print(0)
        return

    digits = []

    while n > 0:
        digit = n % 10
        digits.append(digit)
        n = n // 10

    for i in range(len(digits) - 1, -1, -1):
        print(digits[i])

print_digits(n)