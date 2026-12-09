def greet(name):
    return f"Hello and good morning , {name}!"

for person in ["Asha", "Ravi", "Meera"]:
    print(greet(person))

def shout(name):
    return greet(name).upper()

print(shout("team"))