#Exercício - Horóscopo baseado na data de nascimento
#Nome: João Pedro de Oliveira
#26/08/2025
#entrada
op = int(input("Digite 1 para descobrir seu signo ou 0 para sair: "))

def breakfunction():
    if dia < 1 or dia > 31 or mes < 1 or mes > 12:
        print("Data inválida")
        exit()    

#processamento
if (op == 0):
    print("Programa encerrado")
    exit()

elif (op == 1):
    dia = int(input("Digite o dia do seu nascimento (1-31): "))
    mes = int(input("Digite o mês do seu nascimento (1-12): "))
    breakfunction()
    if (mes == 1 and dia >= 20) or (mes == 2 and dia <= 18):
        signo = "Aquário"
    elif (mes == 2 and dia >= 19) or (mes == 3 and dia <= 20):
        signo = "Peixes"
    elif (mes == 3 and dia >= 21) or (mes == 4 and  dia <= 19):
        signo = "Áries"    
    elif (mes == 4 and dia >= 20) or (mes == 5 and dia <= 20):
        signo = "Touro"
    elif (mes == 5 and dia >= 21) or (mes == 6 and dia <= 20):
        signo = "Gêmeos"
    elif (mes == 6 and dia >= 21) or (mes == 7 and dia <= 22):
        signo = "Câncer"
    elif (mes == 7 and dia >= 23) or (mes == 8 and dia <= 22):
        signo = "Leão"
    elif (mes == 8 and dia >= 23) or (mes == 9 and dia <= 22):
        signo = "Virgem"
    elif (mes == 9 and dia >= 23) or (mes == 10 and dia <= 22):
        signo = "Libra"
    elif (mes == 10 and dia >= 23) or (mes == 11 and dia <= 21):
        signo = "Escorpião"
    elif (mes == 11 and dia >= 22) or (mes == 12 and dia <= 21):
        signo = "Sagitário"
    elif (mes == 12 and dia >= 22) or (mes == 1 and dia <= 19):
        signo = "Capricórnio"  
    else:
        signo = "Data inválida"

#saída
print(f"Seu signo é: {signo}")
exit()