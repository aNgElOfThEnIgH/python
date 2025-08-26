#Exercício de fixação - validação de ano bissexto
#entrada
op = int(input("Digite 1 para verificar se um ano é bissexto ou 0 para sair: "))
ano = int(input("Digite um ano: "))

#processamento
if (op == 0):
    print("Programa encerrado")
    exit()

elif (op == 1):
    if (ano % 4 == 0):
        print(f"{ano} é um ano bissexto")
    else:
        print(f"{ano} não é um ano bissexto")

#saída
print("Fim do programa")
exit()