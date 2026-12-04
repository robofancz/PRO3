# mogger = "mogg"
# print(mogger)
# print(type(mogger))
# print(id(mogger))

# cislo = 1
# cislo2 = 1
# print(cislo)
# print(type(cislo))
# print(id(cislo))
# print(cislo2)
# print(type(cislo2))
# print(id(cislo2))

# cislo2 = 2
# print(cislo2)
# print(type(cislo2))
# print(id(cislo2))

# cislo = cislo2
# print(cislo)
# print(type(cislo))
# print(id(cislo))

# cislo2 = 2.
# print(cislo2)
# print(type(cislo2))
# print(id(cislo2))

# cislo3 = int(cislo2)
# print(cislo3)
# print(type(cislo3))
# print(id(cislo3))

try:
    cislo1 = int(input("Zadej cislo: "))
    cislo1 = cislo1 + 1
    print("Zadane cislo + 1 je: ", cislo1)
except ValueError:
    print("Neplatne vstupni hodnoty.")

print("\n")