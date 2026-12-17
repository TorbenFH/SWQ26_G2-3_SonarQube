# Korrekturen von TNKR

import random

def is_positive(value):
    return value > 0

def main():
    value = int(input("Enter a number: "))

    # Gratuitous Boolean expression
    if is_positive(value):
        print("The number is positive.")
    else:
        print("The number is not positive.")

if __name__ == "__main__":
    main()

