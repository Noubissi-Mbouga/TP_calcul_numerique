"""
    on veut resoudre le systeme d'equation suivant
    x+y=1
    x-y=1
    3x+y=3
"""

mat = [
    [1,1,1],
    [1,-1,1],
    [3,1,3]
]

# Élimination de x
for i in range(1, 3):
    coeff = mat[i][0] / mat[0][0]
    for j in range(3):
        mat[i][j] = mat[i][j] - coeff * mat[0][j]

# Élimination de y
coeff = mat[2][1] / mat[1][1]
for j in range(3):
    mat[2][j] = mat[2][j] - coeff * mat[1][j]

# Remontée
y = mat[1][2] / mat[1][1]
x = (mat[0][2] - mat[0][1] * y) / mat[0][0]

print(" Méthode du pivot de Gauss ")
print(f"les solutions de ce systeme sont:  x={x}  et y={y}")