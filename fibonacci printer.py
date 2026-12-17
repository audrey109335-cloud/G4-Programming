"""
Filename: fibonacci_printer.py
Author: <Francisco, Audrey>
Created: <11/20/2026>
Instructor: Burgess
"""

def n_fibonacci():
    n = input("Enter a non-negative whole number on the line below.\n")
    n = int(n)
    print(f"Generating a standard Fibonacci sequence of {n} elements.")
    a = 0
    b = 1
    sequence = []

    for i in range(n):
        sequence.append(str(a))
        next_num = a + b
        a = b
        b = next_num
    print(",".join(sequence))
# You should not need to change any code below this point
def main():
    print("This program displays the standard Fibonacci sequence that is n elements long.")
    running = "y"
    while running == "y":
        n_fibonacci()
        running = input("Print another sequence? (y/N)\n").lower()
    print("Thank you for using this standard Fibonacci sequence printer!")

if __name__ == "__main__":
    main()