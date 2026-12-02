def ler_alunos(quantidade):
    alunos = []
    for i in range(quantidade):
        nome = input(f"Nome do aluno {i + 1}: ").strip()
        idade = int(input("Idade: "))
        altura = float(input("Altura em metros: ").replace(",", "."))
        alunos.append((nome, idade, altura))
    return alunos


def calcular_media_alturas(alunos):
    total = 0
    for aluno in alunos:
        total += aluno[2]
    return total / len(alunos)


def filtrar_alunos(alunos, media):
    resultado = []
    for nome, idade, altura in alunos:
        if idade > 13 and altura < media:
            resultado.append((nome, idade, round(altura, 2)))
    return resultado


def main():
    alunos = ler_alunos(30)
    media = calcular_media_alturas(alunos)
    print(f"Média de altura: {media:.2f} m")
    print("Alunos com mais de 13 anos e altura abaixo da média:")
    for nome, idade, altura in filtrar_alunos(alunos, media):
        print(f"{nome} - {idade} anos - {altura:.2f} m")


if __name__ == "__main__":
    main()
