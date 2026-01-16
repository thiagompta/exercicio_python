def contacomgorjeta(total_conta, total_gorjeta):
    total_gorjeta = total_gorjeta/100
    total_gorjeta = total_gorjeta * total_conta
    soma = total_gorjeta + total_conta
    return soma

conta = float(input("Digite o valor da conta: \n"))
gorjeta = float(input("Digite o valor da gorjeta: \n"))
print(f"O valor da gorjeta: R$: {gorjeta}")
print(f"O total a pagar: R$:{contacomgorjeta(conta, gorjeta)}")

