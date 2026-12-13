class MyClass(object):
    def __init__(self):
        self.message = 'Hello'
       



if not a == 2:        # Noncompliant
    b = not i < 10    # Noncompliant



from typing import List

def foo(elements: List[str]):
    for elt in elements:
        if elt.isnumeric():
            break
    else:
        raise ValueError("List does not contain any number")
    return elt

def bar(elements: List[str]):
    for elt in elements:
        if elt.isnumeric():
            return elt
    raise ValueError("List does not contain any number")
