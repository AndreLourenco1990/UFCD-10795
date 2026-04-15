saldo = float(input("Saldo: "))
cheque = float(input("Valor do cheque: "))

if cheque <= saldo:
    saldo = saldo - cheque
    print("Cheque descontado.")
    print("Novo saldo:", saldo)
else:
    print("Saldo insuficiente.")