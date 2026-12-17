def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = int(n ** 0.5) + 1
    for i in range(3, limit, 2):
        if n % i == 0:
            return False
    return True


def sum_primes(start: int, end: int) -> int:
    return sum(n for n in range(start, end + 1) if is_prime(n))


if __name__ == "__main__":
    result = sum_primes(1, 10000)
    print(f"Sum of all prime numbers between 1 and 10000: {result}")
