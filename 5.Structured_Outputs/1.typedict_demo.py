from typing import TypedDict

class Person(TypedDict):

    name: str
    age: int

new_Person: Person = {'name': 'Udit', 'age': 22}

print(new_Person)