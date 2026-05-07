#Sintaxe: def <nome_função> (arg1,arg2......argn)
def soma(a,b):
    resultado = a+b
    return resultado
 
def subtra(a,b):
    resultado = a - b
    return resultado
 
def multiplica(a,b):
    resultado = a*b
    return resultado
 
def divisa(a,b):
    if b==0:
        print ("Não existe divisão")
    resultado = a/b
    return resultado
#Chamada
while True:
    print("\n ======= CALCULADORA ======")
    print("1 - SOMA")
    print("2 - SUBTRAÇÃO")
    print("3 - MULTIPLICAÇÃO")
    print("4 - DIVISÃO")
    print("5 - SAIR")
    opcao = int(input("Digite a opção: "))
    match opcao:
        case 1:
            n1=int(input("Digite o 1º valor--->"))
            n2=int(input("Digite o 2º valor--->"))
            #res = soma(n1,n2)
            print("Soma -->", res(soma(n1,n2)))
        case 2:
            n1=int(input("Digite o 1º valor--->"))
            n2=int(input("Digite o 2º valor--->"))
            res = subtra(n1,n2)
            print("Subtração -->", res)
        case 3:
            n1=int(input("Digite o 1º valor--->"))
            n2=int(input("Digite o 2º valor--->"))
            res = multiplica (n1,n2)
            print("Multiplicação -->", res)
        case 4:
            n1=int(input("Digite o 1º valor--->"))
            n2=int(input("Digite o 2º valor--->"))
            res = divisa (n1,n2)
            print("Divisão -->", res)
        case 5:
            print("Encerrando o programa")
            break
        case _:
            print("Opção inválida")
   
 