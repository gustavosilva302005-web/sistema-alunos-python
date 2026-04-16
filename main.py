alunos = []

while True:
    print("\n--- SISTEMA DE ALUNOS ---")
    print("1 - Cadastrar aluno")
    print("2 - Listar alunos")
    print("3 - Ver média da turma")
    print("4 - Mostrar maior nota")
    print("5 - Mostrar menor nota")
    print("6 - Editar cadastro")
    print("7 - Remover cadastro")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        nome = input("Digite o nome do aluno: ")
        nota = float(input("Digite a nota do aluno: "))

        if 0 <= nota <= 10:
            alunos.append([nome, nota])
            print("Cadastro realizado com sucesso!")
        else:
            print("Nota inválida. Digite uma nota entre 0 e 10.")

    elif opcao == 2:
        if len(alunos) > 0:
            print("\n--- LISTA DE ALUNOS ---")
            for aluno in alunos:
                print(f"Nome: {aluno[0]} | Nota: {aluno[1]}")
        else:
            print("Nenhum aluno foi cadastrado.")

    elif opcao == 3:
        if len(alunos) > 0:
            soma = 0

            for aluno in alunos:
                soma += aluno[1]

            media = soma / len(alunos)
            print(f"Média da turma: {media:.2f}")
        else:
            print("Nenhum aluno cadastrado.")

    elif opcao == 4:
        if len(alunos) > 0:
            maior = alunos[0]

            for aluno in alunos:
                if aluno[1] > maior[1]:
                    maior = aluno

            print(f"Maior nota: {maior[0]} - {maior[1]}")
        else:
            print("Nenhum aluno cadastrado.")

    elif opcao == 5:
        if len(alunos) > 0:
            menor = alunos[0]

            for aluno in alunos:
                if aluno[1] < menor[1]:
                    menor = aluno

            print(f"Menor nota: {menor[0]} - {menor[1]}")
        else:
            print("Nenhum aluno cadastrado.")

    elif opcao == 6:
        nome = input("Digite o nome do aluno para editar: ")

        for i, aluno in enumerate(alunos):
            if aluno[0] == nome:
                nova_nota = float(input("Digite a nova nota: "))

                if 0 <= nova_nota <= 10:
                    alunos[i] = [nome, nova_nota]
                    print("Aluno atualizado com sucesso!")
                else:
                    print("Nota inválida. Digite uma nota entre 0 e 10.")
                break
        else:
            print("Aluno não encontrado.")

    elif opcao == 7:
        nome = input("Digite o nome do aluno para remover: ")

        for aluno in alunos:
            if aluno[0] == nome:
                alunos.remove(aluno)
                print("Aluno removido com sucesso!")
                break
        else:
            print("Aluno não encontrado.")

    elif opcao == 0:
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida. Tente novamente.")