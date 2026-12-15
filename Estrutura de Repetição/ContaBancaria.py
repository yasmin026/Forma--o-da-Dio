saldo = 0
limite = 1000
extrato = ""
numero_saques = 0
limite_saques = 20

print(" ------- BANCO DA DIO ------- ")
nome = input("Informe seu nome: ")

print(f"Olá {nome}, seja bem vindo ao Banco da Dio!")
print("Escolha uma das opções abaixo: ")
print("1 - Conta Corrente")
print("2 - Conta Poupança")

tipo_conta = int(input("Informe o tipo de conta: "))

while True:
    print("------- MENU -------")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Ver Extrato")
    print("4 - Sair")
    opcao = int(input("Informe a opção desejada: "))
    
    if opcao == 1:
        valor = float(input("Informe o valor do deposito: R$"))
        if valor > 0 :
            saldo += valor
            extrato += f"R${valor}"
            print(f"Depósito de R${valor} realizado com sucesso!")
        else:
            print("Operação falhou! O valor informado é inválido.")
    elif opcao == 2:
        valor = float(input("Informe o valor do saque: R$"))
        if valor <= 0:
            print("Operação falhou! O valor informado é inválido.")
        elif valor > saldo:
            print("Operação falhou! Saldo insuficiente.")
        elif numero_saques >= limite_saques:
            print("Operação falhou! Número máximo de saques excedido.")
        else:
            saldo -= valor
            numero_saques += 1
            extrato += "Sacou o valor{valor}"
            print(f"Saque de R${valor:.2f} realizado com sucesso!")
    elif opcao == 3:
        print("------- EXTRATO -------")
        
        for operacao in extrato:
            print(operacao)
            print(f"Saldo atual: R${saldo:.2f}")
    elif opcao == 4:
        print("Obrigado por utilizar o Banco da Dio!")
        break