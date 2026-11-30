def next_number(n):
    if n%2 == 0:
        return n/2
    else:
        return 3*n + 1


# best_length = 0
# # best_sequence = None
# for i in range(1,10**6, 2):
#     number = i
#     count = 0
#     # sequence = []
#     while next_number(number) != 1:
#         # print(i)
#         number = next_number(number)
#         count += 1
#         # sequence.append(number)
#     if count>best_length:
#         best_length = count
#         # best_sequence = sequence
#         print(best_length)
#         print(i)
# print(best_length)


# nombre impaire
# 
# 837799
d = {}
best_length = 0
for i in range(1,10**6, 2):
    number = i 
    count = 0
    new_number = True
    while next_number(number) != 1:
        number = next_number(number)
        if number in d:
            count += d[number]
            new_number = False
            number = 1
            break
        count +=1
    if count>best_length:
        best_length = count
        # print(best_length)
        # print(i)
    if new_number or count - d.get(number, 0) > 5:
        d[i] = count

print(best_length)
# print(d)
