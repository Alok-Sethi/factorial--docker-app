def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        try:
            n = int(sys.argv[1])
        except ValueError:
            print("Usage: python factorial.py [non-negative-integer]")
            sys.exit(1)
    else:
        try:
            n = int(input("Enter a non-negative integer: "))
        except ValueError:
            print("Invalid input")
            sys.exit(1)

    try:
        print(f"{n}! = {factorial(n)}")
    except ValueError as e:
        print(e)
        sys.exit(1)
