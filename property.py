class Person:
    def __init__(self, name):
        self._name = name  # convention: _name is meant to be 'private'

    # Getter
    @property
    def name(self):
        print("Getting name...")
        return self._name

    # Setter
    @name.setter
    def name(self, value):
        print("Setting name...")
        if not isinstance(value, str):
            raise ValueError("Name must be a string!")
        self._name = value

    # Deleter
    @name.deleter
    def name(self):
        print("Deleting name...")
        del self._name

person = Person("Alice")

print(person.name)     # 👈 calls getter
person.name = "Bob"    # 👈 calls setter
del person.name        # 👈 calls deleter

# Getting name...
# Alice
# Setting name...
# Deleting name...

# | Decorator    | Purpose                          |
# | ------------ | -------------------------------- |
# | `@property`  | Used to define a getter          |
# | `@x.setter`  | Used to define a setter for `x`  |
# | `@x.deleter` | Used to define a deleter for `x` |

