"""
Filename: <3x3 Grid Calculator>
Author: Francisco, Audrey
Created: 12-15-26
Instructor: Burgess
"""

grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

total_sum = 0
total_product = 1

print("Grid:")
for row in grid:
    print(row[0], row[1], row[2])
for row in grid:
    for num in row:
        total_sum = total_sum + num
        total_product = total_product * num
print()
print("Sum:", total_sum)
print("Product:", total_product)