#esse foi o jeito que eu fiz mas nao é a maneira correta pois tira um pouco da interacao que o usuario pode ter o correto esta com o nome corrigido
lista = []

# 1 Permitir adicionar elementos
while True:
    valor = input("Digite um valor (ou '.' para sair): ")
   
    if valor == ".":
        break
   
    lista.append(valor)

# 2 Remover o último elemento
if len(lista) > 0:
    removido = lista.pop()  # remove o último elemento
    print("Elemento removido (pop):", removido)
else:
    print("Lista vazia, nada para remover com pop.")
 
print("Lista atual:", lista)

# 3 Remover um valor específico

valor_remover = input("\nDigite um valor para remover: ")
 
if valor_remover in lista:
    lista.remove(valor_remover)  # remove a primeira ocorrência
    print("Valor removido com sucesso.")
else:
    print("Valor não encontrado na lista.")
 
print("Lista atual:", lista)

# 4 Buscar a posição de um valor

valor_busca = input("\nDigite um valor para buscar posição: ")
 
if valor_busca in lista:
    posicao = lista.index(valor_busca)  # retorna o índice
    print("O valor está na posição:", posicao)
else:
    print("Valor não encontrado.")


# 5 Contar quantas vezes um valor aparece

valor_contar = input("\nDigite um valor para contar: ")
quantidade = lista.count(valor_contar)

print("O valor aparece", quantidade, "vez(es).")
# 6 Ordenar a lista
lista.sort()  # ordena em ordem crescente
print("\nLista ordenada:", lista)

# 7 inverter a lista 
lista.reverse()  # inverte a ordem
print("Lista invertida:", lista)
