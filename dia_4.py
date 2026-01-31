numeros = [1, 5, 4, 6, 9, 12, 13]

pares = 0
impares = 0

for n in numeros:
    if n % 2 == 0:
        pares += 1
    else:
        impares += 1
print("Lista: ", numeros)
print("Cantidad de pares: ", pares)
print("Cantidad de impares: ",impares)