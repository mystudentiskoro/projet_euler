def nth_prime(n):
    if n < 1:
        raise ValueError("n doit être un entier positif (>= 1)")

    count = 0
    last_prime = 0
    i = 2

    while count < n:
        is_prime = True
        for j in range(2, int(i ** 0.5) + 1):
            if i % j == 0:
                is_prime = False
                break

        if is_prime:
            count += 1
            last_prime = i

        i += 1

    return last_prime


print(nth_prime(10001)) 