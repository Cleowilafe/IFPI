def ler_jogadores(quantidade):
    jogadores = []
    for i in range(quantidade):
        nome = input(f"Nome do jogador {i + 1}: ").strip()
        altura = float(input("Altura em metros: ").replace(",", "."))
        jogadores.append((nome, altura))
    return jogadores


def encontrar_mais_alto(jogadores):
    maior = jogadores[0]
    for jogador in jogadores:
        if jogador[1] > maior[1]:
            maior = jogador
    return maior


def calcular_media(jogadores):
    total = 0
    for jogador in jogadores:
        total += jogador[1]
    return total / len(jogadores)


def acima_da_media(jogadores, media):
    resultado = []
    for nome, altura in jogadores:
        if altura > media:
            resultado.append((nome, altura))
    return resultado


def main():
    jogadores = ler_jogadores(12)
    media = calcular_media(jogadores)
    mais_alto = encontrar_mais_alto(jogadores)
    print(f"Mais alto: {mais_alto[0]} - {mais_alto[1]:.2f} m")
    print(f"Média: {media:.2f} m")
    print("Acima da média:")
    for nome, altura in acima_da_media(jogadores, media):
        print(f"{nome} - {altura:.2f} m")


if __name__ == "__main__":
    main()
