import random


def jogoadivinha():
    computador = range(1,101)
    numerosecreto = random.choice(computador)
    while True:
        try:
            numero = int(input())
            if numero < 1 or numero > 100:
                print("Entrada inválida: Número fora do intervalo! Digite um número entre 1 e 100.")
            elif numero < numerosecreto:
                print("Muito baixo! Tente novamente:")
            elif numero > numerosecreto:
                print("Muito alto! Tente novamente:")
            elif numero == numerosecreto: 
                 print(f"Parabéns! Você acertou o número {numerosecreto}.")
                 break  
        except ValueError:
            print("Entrada inválida: digite apenas numeros.")
print("Tente adivinhar o número (1-100):")
jogoadivinha()

