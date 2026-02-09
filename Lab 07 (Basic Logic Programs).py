
parent = [
    ("Rafiq", "Sara"),
    ("Rafiq", "Hasib"),
    ("Sara", "Tanvir"),
    ("Hasib", "Anika")
]

male = ["Burhan", "Rafin", "Sifat", "Sayem"]
female = ["Sara", "Anika"]


def is_parent(x, y):
    return (x, y) in parent


def is_father(x, y):
    return is_parent(x, y) and x in male


def is_mother(x, y):
    return is_parent(x, y) and x in female

def is_grandparent(x, y):
    for p in parent:
        if p[0] == x:
            if is_parent(p[1], y):
                return True
    return False



print("Is Rafiq parent of Sara?", is_parent("Rafiq", "Sara"))
print("Is Rafiq father of Hasib?", is_father("Rafiq", "Hasib"))
print("Is Sara mother of Tanvir?", is_mother("Sara", "Tanvir"))
print("Is Rafiq grandparent of Tanvir?", is_grandparent("Rafiq", "Tanvir"))

