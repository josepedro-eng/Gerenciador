def carregar_tarefas():
    try:
        with open("tarefas.txt", "r") as arquivo:
            return [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        return []


def salvar_tarefas(tarefas):
    with open("tarefas.txt", "w") as arquivo:
        for tarefa in tarefas:
            arquivo.write(tarefa + "\n")


def listar_tarefas(tarefas):
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    print("\nTarefas:")
    for i, tarefa in enumerate(tarefas):
        print(f"{i + 1}. {tarefa}")


def adicionar_tarefa(tarefas):
    tarefa = input("Digite a nova tarefa: ")
    tarefas.append(f"[ ] {tarefa}")
    salvar_tarefas(tarefas)
    print("Tarefa adicionada com sucesso!")


def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    try:
        indice = int(input("Digite o número da tarefa concluída: ")) - 1
        tarefas[indice] = tarefas[indice].replace("[ ]", "[X]")
        salvar_tarefas(tarefas)
        print("Tarefa concluída!")
    except (ValueError, IndexError):
        print("Opção inválida.")


def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    try:
        indice = int(input("Digite o número da tarefa para remover: ")) - 1
        tarefas.pop(indice)
        salvar_tarefas(tarefas)
        print("Tarefa removida!")
    except (ValueError, IndexError):
        print("Opção inválida.")


def menu():
    tarefas = carregar_tarefas()

    while True:
        print("\n--- GERENCIADOR DE TAREFAS ---")
        print("1 - Listar tarefas")
        print("2 - Adicionar tarefa")
        print("3 - Concluir tarefa")
        print("4 - Remover tarefa")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            listar_tarefas(tarefas)
        elif opcao == "2":
            adicionar_tarefa(tarefas)
        elif opcao == "3":
            concluir_tarefa(tarefas)
        elif opcao == "4":
            remover_tarefa(tarefas)
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")


menu()
