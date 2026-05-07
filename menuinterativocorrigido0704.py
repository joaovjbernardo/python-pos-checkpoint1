# Lista inicial vazia
lista = []
 
opcao = -1
 
while opcao != 0:
    print("\n===== MENU =====")
    print("1 - Adicionar elemento")
    print("2 - Remover último (pop)")
    print("3 - Remover valor específico")
    print("4 - Buscar posição (index)")
    print("5 - Contar ocorrências (count)")
    print("6 - Ordenar lista (sort)")
    print("7 - Inverter lista (reverse)")
    print("8 - Exibir lista")
    print("0 - Sair")
 
    opcao = int(input("Escolha uma opção: "))
 
    # 1 - Adicionar
    if opcao == 1:
        valor = input("Digite um valor: ")
        lista.append(valor)
        print("Valor adicionado.")
 
    # 2 - Remover último
    elif opcao == 2:
        if len(lista) > 0:
            removido = lista.pop()
            print("Removido:", removido)
        else:
            print("Lista vazia.")
 
    # 3 - Remover valor específico
    elif opcao == 3:
        valor = input("Digite o valor a remover: ")
        if valor in lista:
            lista.remove(valor)
            print("Valor removido.")
        else:
            print("Valor não encontrado.")
 
    # 4 - Buscar posição
    elif opcao == 4:
        valor = input("Digite o valor para buscar: ")
        if valor in lista:
            print("Posição:", lista.index(valor))
        else:
            print("Valor não encontrado.")
 
    # 5 - Contar ocorrências
    elif opcao == 5:
        valor = input("Digite o valor: ")
        print("Quantidade:", lista.count(valor))
 
    # 6 - Ordenar lista
    elif opcao == 6:
        lista.sort()
        print("Lista ordenada.")
 
    # 7 - Inverter lista
    elif opcao == 7:
        lista.reverse()
        print("Lista invertida.")
 
    # 8 - Exibir lista
    elif opcao == 8:
        print("Lista:", lista)
 
    # 0 - Sair
    elif opcao == 0:
        print("Encerrando o sistema...")
 
    else:
        print("Opção inválida.")