def is_happy(n: int) -> bool:
    """
    Determine whether an integer is a happy number.

    A happy number is obtained through an iterative process:
    - Take a positive integer.
    - Replace it with the sum of the squares of its decimal digits.
    - Repeat this process.
    
    If the sequence eventually reaches 1, the number is considered happy.
    If the sequence falls into a repeating cycle without reaching 1, 
    the number is unhappy.

    :param n: Positive integer to evaluate.
    :return: True if n is a happy number, otherwise False.

    :Examples:

    >>> is_happy(19)
    True
    >>> is_happy(2)
    False
    """
    previous_numbers = set()
    while (n != 1) and (n not in previous_numbers):
        previous_numbers.add(n)
        n = sum([int(i)**2 for i in str(n)])
    return n == 1


if __name__ == "__main__":
    assert is_happy(19), 'Test Case 1 Failed'
    assert not is_happy(2), 'Test Case 2 Failed'
    assert is_happy(44), 'Test Case 3 Failed'
    assert is_happy(86), 'Test Case 4 Failed'
    assert is_happy(139), 'Test Case 5 Failed'

    print('All test cases pass')
