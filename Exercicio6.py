import os
import random
def escolhadocomputador():
    computador = ["pedra","papel","tesoura"]
    escolha = random.choice(computador)
    return escolha
def escolhadojogador():
    while True:
        try:
            jogador = int(input("Digite o numero de sua escolha: 1.pedra, 2.papel ou  3.tesoura?\n"))
            if jogador == 1:
                return "pedra"
            elif jogador == 2:
                return "papel"
            elif jogador == 3:
                return "tesoura"
            else:
                print("Opção inválida. Digite 1, 2 ou 3.")
        except ValueError:
             print("Entrada inválida. Digite apenas números.")
os.system("cls")
jogador = escolhadojogador()
computador = escolhadocomputador()
print(f"Computador escolheu: {computador}")
if jogador == computador:
    print("Empate!")
elif jogador == "pedra" and computador == "tesoura":
    print("Você venceu!")
elif jogador == "tesoura" and computador == "papel":
    print("Você venceu!")
elif jogador == "papel" and computador == "pedra":
    print("Você venceu!")
else:
    print("Você perdeu!")