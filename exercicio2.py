v = [3, -15, 20, 7, -2]

# 1. Exibir apenas os números negativos
print("Números negativos:")
for n in v:
    if n < 0:
        print(n)

# 2. Soma dos números positivos
soma_positivos = 0
for n in v:
    if n > 0:
        soma_positivos += n

print("Soma dos positivos:", soma_positivos)

# 3. Exibir números ímpares
print("Números ímpares:")
for n in v:
    if n % 2 != 0:
        print(n)

# 4. Exibir números pares e positivos
print("Números pares e positivos:")
for n in v:
    if n > 0 and n % 2 == 0:
        print(n)

# 5. Verificar se um número informado pelo usuário está no vetor
numero = int(input("Digite um número: "))

if numero in v:
    print("O número está no vetor!")
else:
    print("O número NÃO está no vetor.")