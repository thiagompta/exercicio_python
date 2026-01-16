def calculadora():
    operacoes = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y,
        "/": lambda x, y: x / y
    }
    
    try:
        a = float(input("Digite o primeiro número: "))
        operacao = input("Escolha a operação (+, -, *, /): ")
        b = float(input("Digite o segundo número: "))

        if operacao not in operacoes:
            print("Operação inválida.")
            return

        resultado = operacoes[operacao](a, b)
        print(f"Resultado: {resultado}")

    except ValueError:
        print("Erro: entrada inválida. Digite apenas números.")
    except ZeroDivisionError:
        print("Erro: divisão por zero não é permitida.")
calculadora()

    
