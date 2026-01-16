cpf = input("Digite o seu CPF:\n")
if not cpf.isdigit():
    print("Erro: O CPF deve conter apenas números")
elif len(cpf) != 11:
    print("Erro: O CPF deve ter exatamente 11 dígitos")
else:
    print("CPF válido")