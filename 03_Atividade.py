#Apresentção
print("Algoritimo que solicita 12 numeros e ordena em uma lista e apresenta sem os o 1º e o 2° numero ")
print()

numeros = []

for i in range(12):
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    numeros.append(numero)
valores_meio = numeros[1:-1]
for i in numeros:
    print(f"valores_meio: {i} ")
    

