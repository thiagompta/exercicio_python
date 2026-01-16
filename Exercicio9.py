import os
tarefas = []

while True:
    try:
        print("1. Adicionar tarefas")
        print("2. Visualizar tarefas")
        print("3. Remover tarefa")
        print("4. Sair")

        numero = int(input("Escolha uma opção:\n"))

        if numero == 1:
            os.system("cls")
            addtarefa = input("Digite a tarefa: ")
            tarefas.append(addtarefa)
            print("Tarefa adicionada!")
            os.system("cls")

        elif numero == 2:
            os.system("cls")
            if not tarefas:
                print("Não há tarefas a serem exibidas.")
            else:
                print("Tarefas:")
                for i, tarefa in enumerate(tarefas, start=1):
                    print(f"{i}. {tarefa}")
            

        elif numero == 3:
            os.system("cls")
            if not tarefas:
                print("Erro: Nenhuma tarefa para remover.")
            else:
                print("Tarefas:")
                for i, tarefa in enumerate(tarefas, start=1):
                    print(f"{i}. {tarefa}")

                excluir = int(input("Digite o número da tarefa a ser removida: "))

                if excluir < 1 or excluir > len(tarefas):
                    print("Erro: Número de tarefa inválido.")
                else:
                    removida = tarefas.pop(excluir - 1)
                    print(f"Tarefa '{removida}' removida!")
            

        elif numero == 4:
            os.system("cls")
            print("Saindo do gerenciador de tarefas. Até mais!")
            break

        else:
            os.system("cls")
            print("Erro: Opção inválida! Escolha uma opção entre 1 e 4.")

    except ValueError:
        os.system("cls")
        print("Erro: Entrada inválida. Digite apenas números.")






