def sacar (valor):
    saldo = 500
    
    if saldo >= valor :
        print("valor sacado !")
        print("Retire seu dinheiro no caixa.")
    else:
        print("Saldo insuficiente, Deposite para sacar!")
        print("Obrigada, por usar nosso sistema!")

 def depositar(valor):
    saldo = 500
    saldo += valor
    
    sacar(1000) 
sacar(200)