def calculo(x):
    return 3 * (x ** 2) - 3

x = float(input("Informe qual valor x:"))
print()

resultado = calculo(x)

print(f"O resultado desse valor no triplo do quadrado deste numero subtraido por 3 é: {resultado: .2f}")