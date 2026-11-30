def next_number(n):
    if n % 2 == 0:
        return n / 2
    else:
        return 3*n + 1


dp = {}
best_length = 0
best_seq = 0

for start in range(1,10**6, 2):
    number = start
    count = 0
    stack = []
    while number != 1:
        if number in dp:
            count += dp[number]
            break
        stack.append(number)
        number = next_number(number)
        count += 1
    for (i, elem) in enumerate(stack):
        dp[elem] = count-i
    
    if count > best_length:
        best_length = count
        best_seq = start

print(best_length, best_seq)
    
