with open("13.txt", "r") as file:
    sum = 0
    for line in file:
        sum += int(line)
    retu = ""
    for i in range(0,10):
        retu += str(sum)[i]
print(retu)
