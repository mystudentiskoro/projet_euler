with open("11.txt", "r", encoding="utf-8") as file:
    matrix = []
    for line in file:
        row = line.strip().split()
        if not row:  # ignore les éventuelles lignes vides
            continue
        matrix.append([int(x) for x in row])

print(matrix)
rows = len(matrix)
cols = len(matrix[0])
directions = [
    (0, 1),  # droite
    (1, 0),  # bas
    (1, 1),  # diagonale bas-droite
    (-1, 1),  # diagonale haut-droite
]

best_product = 0
best_four = []

for i in range(rows):
    for j in range(cols):
        for di, dj in directions:
            end_i = i + 3 * di
            end_j = j + 3 * dj
            if 0 <= end_i < rows and 0 <= end_j < cols:
                four = [matrix[i + k * di][j + k * dj] for k in range(4)]
                product = four[0] * four[1] * four[2] * four[3]
                if product > best_product:
                    best_product = product
                    best_four = four

print(best_product, best_four)
