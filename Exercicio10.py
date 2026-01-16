
def cedulasentregues(saque):
    cedulas = [100,50,20,10,5,2]
    restante = saque
    resultado = {}
    for cedula in cedulas:
            quantidade = restante // cedula
            if quantidade > 0:
                  resultado[cedula] = quantidade
                  restante -= quantidade * cedula
    print("Cédulas entregues:")
    for cedula, quantidade in resultado.items():
          print(f'{quantidade} de R$ {cedula}')
try:
    saque = int(input("Digite o valor do saque: "))
    if saque <= 0:
      print("Erro: O valor não deve ser negativo.")
    elif saque % 2 != 0:
      print("Erro: O valor deve ser múltiplo de 2.")
    else:
         cedulasentregues(saque)
except ValueError:
     print("Erro: Digite um valor numerico válido.")