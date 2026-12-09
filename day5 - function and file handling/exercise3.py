def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def analyze_number(n):
    if(n == 0):
        return "Zero"

    if(n % 2 == 0):
        parity = "Even"
    else:
        parity = "Odd"

    if n < 0:
        sign = "Negative"
    elif is_prime(n):
        sign = "Prime"
    else:
        sign = "Positive"

    return f"{parity} {sign}"

print(analyze_number(7))
print(analyze_number(-2))
print(analyze_number(9))
print(analyze_number(0))