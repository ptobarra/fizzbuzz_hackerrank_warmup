def fizzBuzz(n):
    """
    Print FizzBuzz sequence from 1 to n.

    For each integer i from 1 to n, prints:
    - 'FizzBuzz' if i is divisible by both 3 and 5
    - 'Fizz' if i is divisible by 3 only
    - 'Buzz' if i is divisible by 5 only
    - The number itself otherwise

    Args:
        n (int): A positive integer representing the upper limit of the sequence

    Returns:
        None: Prints output directly to stdout
    """
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


n = int(
    input(
        "Give me a positive natural number to let you know if it is divisible by 3 and 5, only by 3 or only by 5: "
    )
)
fizzBuzz(n)
