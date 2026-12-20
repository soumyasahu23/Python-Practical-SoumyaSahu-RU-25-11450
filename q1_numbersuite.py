# Name: Soumya Sahu
# Roll Number: RU-25-11450
# Unit: 1
# Question Number: 1.1
# Title: Menu-Driven Number Theory & Pattern Suite


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def read_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # explicit type casting
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. Future option (coming soon)")
        print("6. Exit")
        choice = input("Enter choice (1-6): ").strip()

        if not choice.isdigit() or not 1 <= int(choice) <= 6:
            print("Invalid choice, try again.")
            continue  # re-prompt invalid choices

        choice = int(choice)
        if choice == 1:
            n = read_int("Enter a number (>= 2): ", 2)
            print(f"Prime factors of {n}: {prime_factors(n)}")
            print(f"{n} is {'a prime' if is_prime(n) else 'not a prime'} number.")
        elif choice == 2:
            n = read_int("Enter a non-negative number: ", 0)
            print(f"{n} Armstrong: {is_armstrong(n)}")
            print(f"{n} Palindrome: {is_palindrome(n)}")
        elif choice == 3:
            a = read_int("Enter first number (>= 1): ", 1)
            b = read_int("Enter second number (>= 1): ", 1)
            print(f"GCD = {gcd(a, b)}, LCM = {lcm(a, b)}")
        elif choice == 4:
            rows = read_int("Number of rows (1-15): ", 1)
            pyramid(min(rows, 15))
        elif choice == 5:
            pass  # placeholder for a future option
            print("This option is not implemented yet.")
        elif choice == 6:
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
