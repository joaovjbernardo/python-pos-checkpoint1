# Lista inicial vazia
lista = []
 
opcao = -1
 
while opcao != 0:
    print("\n===== MENU =====")
    print("1 - Adicionar elemento(cadastra aluno)")
    print("2 - exibir todos os alunos")
    print("3 - Remover (aluno) específico")
    print("4 - Buscar posição (index)")
    print("5 - Contar ocorrências (count)")
    print("6 - Ordenar lista (sort)")
    print("7 - Inverter lista (reverse)")
    print("8 - Exibir lista")
    print("9 - Sair")
 
    opcao = int(input("Escolha uma opção: "))

    # 1 - Adicionar (cadastrar aluno)
    if opcao == 1:
        nome = input("Digite o nome do aluno: ")
        nota = float(input("Digite a nota do aluno: "))

        aluno = {
            "nome": nome,
            "nota": nota
        }

        lista.append(aluno)
        print("Aluno cadastrado com sucesso.")

    # 2 exibir todos os alunos

    elif opcao == 2:
        print("todos os alunos :", lista)
    
    # 3 - Remover aluno pelo nome
    elif opcao == 3:
        valor = input("Digite o nome que quer remover: ")
        if valor in lista:
            lista.remove(nome)
            print("nome removido.")
        else:
            print("Valor não encontrado.")