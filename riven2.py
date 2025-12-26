# Ввід рядка з числами
line = input("Введіть цілі числа через пробіл: ")

# Перетворення у список чисел
nums = list(map(int, line.split()))

# Знаходимо розмірність: шукаємо кількість стовпців (наприклад, корінь квадратний, якщо квадратна матриця)
# Припустимо, що матриця квадратна n x n
import math
n = int(math.sqrt(len(nums)))
if n * n != len(nums):
    print("Кількість чисел не утворює квадратну матрицю!")
else:
    # Формуємо двовимірний список
    matrix = [nums[i*n:(i+1)*n] for i in range(n)]
    
    # Перевірка вертикальної симетрії (симетрія відносно центрального стовпця)
    is_symmetric = True
    for i in range(n):
        for j in range(n // 2):
            if matrix[i][j] != matrix[i][n - 1 - j]:
                is_symmetric = False
                break
        if not is_symmetric:
            break
    
    print("Матриця:")
    for row in matrix:
        print(row)
    
    if is_symmetric:
        print("Має вертикальну вісь симетрії: ТАК")
    else:
        print("Має вертикальну вісь симетрії: НІ")