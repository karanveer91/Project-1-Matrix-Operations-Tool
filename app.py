import numpy as np

print("Matrix Operations Tool")

rows = int(input("Rows: "))
columns = int(input("Columns: "))

print("Enter Matrix A")

matrix_a = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix_a.append(row)

print("Enter Matrix B")

matrix_b = []

for i in range(rows):
    row = list(map(int, input().split()))
    matrix_b.append(row)

A = np.array(matrix_a)
B = np.array(matrix_b)

print("\nAddition")
print(A + B)

print("\nSubtraction")
print(A - B)

print("\nMultiplication")
print(np.dot(A, B))

print("\nTranspose A")
print(A.T)

print("\nDeterminant A")
print(np.linalg.det(A))