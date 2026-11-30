import math


def count_factors(n):
    count = 0
    limit = math.isqrt(n)
    for i in range(1, limit + 1):
        if n % i == 0:
            count += 1 if i * i == n else 2
    return count


number = 1
i = 1
factors = count_factors(number)
best_factors = factors

while factors <= 500:
    i += 1
    number += i
    factors = count_factors(number)
    if factors > best_factors:
        best_factors = factors
        print(f"Nouveau record : {number} ({factors} diviseurs)")

print("Résultat :", number)