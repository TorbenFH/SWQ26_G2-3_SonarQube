from typing import List


class MyClass(object):
    def __init__(self):
        self.message = 'Hello'


# TNKR: Beide Funktionen suchen die erste Zahl.
def foo(elements: List[str]):
    return bar(elements)


def bar(elements: List[str]):
    for elt in elements:
        if elt.isnumeric():
            return elt
    raise ValueError("List does not contain any number")
