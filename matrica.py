matrica = [
    [12, 35,  7, 24, 18],
    [43,  9, 56, 21, 33],
    [15, 62, 11, 48, 27],
    [39, 14, 75,  6, 51],
    [22, 81, 30, 17, 44]
]
shuma = 0
for i in range(5):
    for j in range(5):
        shuma += matrica[i][j]
print(f"Shuma e matrices eshte: {shuma}")