lista = [] #criando uma lista verdadeiro

while True: #faça enquanto for verdadeiro
    valor = input("Digite um valor (ou '.' para sair): ")

    if valor == ".":
        break

    lista.append(valor)

print("conteudo da lista:", lista)

    