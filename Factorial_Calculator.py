"""
Filename: factorial_calculator.py
Author: <Francisco, Audrey>
Created: <11/12/2026>
Instructor: Burgess
"""

def factorial():
    num=int(input("Enter a non-negative whole number:\n"))
    if num==0:
        print("0!=1")
    else:
        total=1
        print(f"{num}!=",end="")
        for i in range(num,0,-1):
            total=total*i
            if i>1:
                print(f"{i}*",end="")
            else:
                print(f"{i}={total}")

# You should not need to change any code below this point
def main():
    print("This program computes factorials and displays their intermediate calculations.")
    running = "y"
    while running == "y":
        factorial()
        running = input("Do another calculation? (y/N)\n").lower()
    print("Thank you for using this factorial calculator!")

if __name__ == "__main__":
    main()