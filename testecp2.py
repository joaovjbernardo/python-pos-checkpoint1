notas = []
print("Digite notas entre 0 e 10 --> -1 para sair")

while True:
    valor = float(input("Nota-->"))
    
    if valor == -1:
        break
        
    if 0 <= valor <= 10:
        notas.append(valor)
    else:
        print("Valor inválido")

    print("\nLista de notas válidas -->", notas)

    if len(notas) > 0:
        soma = 0
        maior = notas[0]
        menor = notas[0]

        for n in notas:
            soma += n
            if n > maior:
                maior = n
            if n < menor:
                menor = n

        media = soma / len(notas)

        print("\nMédia ---->", media)
        print("Maior nota -->", maior)
        print("Menor nota -->", menor)
        print("Quantidade de notas --->", len(notas))
    else:
        print("\nNão existem notas válidas")

# Parte final
aprovados = []
reprovados = []

for n in notas:
    if n >= 6:
        aprovados.append(n)
    else:
        reprovados.append(n)

print("Aprovados --->", aprovados)
print("Reprovados --->", reprovados)