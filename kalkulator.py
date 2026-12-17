angka1 = float(input("Masukkan angka 1 :"))
operator = input("Masukkan operator(+, -, *, %, /): ")
angka2 = float(input("Masukkan angka 2 :"))

# logika

if operator == "+":
    print(angka1 + angka2)

elif operator == "-":
    print(angka1 - angka2)

elif operator == "*":
    print(angka1 * angka2)

elif operator == "%":
    print(angka1 % angka2)

elif operator == "/":
    print(angka1 / angka2)
