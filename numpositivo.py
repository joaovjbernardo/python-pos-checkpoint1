v = [12, -7, 25, -30, 8]

# 1. Mostrar apenas os números positivos
print("Números positivos:")
for n in v:
    if n > 0:
        print(n)

# 2. Soma dos números negativos
soma_negativos = 0
for n in v:
    if n < 0:
        soma_negativos += n

print("Soma dos negativos:", soma_negativos)

# 3. Mostrar números pares
print("Números pares:")
for n in v:
    if n % 2 == 0:
        print(n)

# 4. Mostrar positivos e ímpares
print("Positivos e ímpares:")
for n in v:
    if n > 0 and n % 2 != 0:
        print(n)

# 5. Verificar se um número está no vetor
numero = int(input("Digite um número: "))

if numero in v:
    print("O número está no vetor!")
else:
    print("O número NÃO está no vetor.")