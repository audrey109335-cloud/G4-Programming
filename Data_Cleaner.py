"""
Filename: <data_cleaner.py>
Author: Francisco, Audrey
Created: 12/11/2026
Instructor: Burgess
"""
raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]

booleans = []
numbers = []
strings = []
for i in range(len(raw_data)):
    if type(raw_data[i]) == bool:
        booleans.append(raw_data[i])
    elif type(raw_data[i]) == int or type(raw_data[i]) == float:
        numbers.append(float(raw_data[i]))
    elif type(raw_data[i]) == str:
        strings.append(raw_data[i])
print("Booleans:", booleans)
print("Numbers:", numbers)
print("Strings:", strings)