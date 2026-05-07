# Cálculo da Equação 2º grau com função
import math
def calcular_delta(a,b,c):
    return b**2 - 4*a*c
 
def calcular_x1(a,b,delta):
    return (-b + math.sqrt(delta))/(2*a)
 
def calcular_x2(a,b,delta):
    return (-b - math.sqrt(delta))/(2*a)
a = float(input("Digite o valor de A ===>"))
b = float(input("Digite o valor de B ===>"))
c = float(input("Digite o valor de c ===>"))
if a==0:
    print("Não é equação de 2º grau")
else:
    delta = calcular_delta(a,b,c)
    print("Delta ==>",delta)
    if delta <0:
        print("Não existe raiz")
    elif delta ==0:
        x = calcular_x1(a,b,delta)
        print ("Raiz Única==>",x)
    else:
        x1 = calcular_x1(a,b,delta)
        x2= calcular_x2 (a,b,delta)
        print("X1 = ",x1)
        print("X2 = ",x2)