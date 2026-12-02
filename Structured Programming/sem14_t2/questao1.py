def ler_numeros(quantidade):
    numeros = []
    for i in range(quantidade):
        numeros.append(int(input(f"Número {i + 1}: ")))
    return numeros


def maior_e_posicao(lista):
    maior = lista[0]
    posicao = 0
    for i in range(1, len(lista)):
        if lista[i] > maior:
            maior = lista[i]
            posicao = i
    return maior, posicao


def main():
    numeros = ler_numeros(10)
    maior, posicao = maior_e_posicao(numeros)
    print("Lista:", numeros)
    print("Maior elemento:", maior)
    print("Posição (índice começando em 0):", posicao)


if __name__ == "__main__":
    main()
