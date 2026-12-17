class Calculator:
    def __init__(self):
        self.value = 0

    def add(self, x, y):
        return x + y


# TNKR: Wie in der ursprünglichen Rechnung 10 addieren.
def fpn(a):
    return 10 + a


if __name__ == "__main__":
    calculator = Calculator()
    result = calculator.add(5, 10)
    print("Result:", result)
