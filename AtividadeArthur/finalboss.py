for i in range(3):
    print("Aluno", i + 1)

    nome = input("Nome: ")
    idade = int(input("Idade: "))

    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))

    aluno = {
        "nome": nome,
        "idade": idade,
        "notas": [n1, n2, n3]
    }

    media = sum(aluno["notas"]) / 3

    print("Media de", aluno["nome"], ":", round(media, 2))
    print()