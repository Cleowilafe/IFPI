def ler_numeros(quantidade):
    numeros = []
    for i in range(quantidade):
        numeros.append(int(input(f"Número {i + 1}: ")))
    return numeros


def remover_repetidos(lista):
    resultado = []
    for numero in lista:
        if numero not in resultado:
            resultado.append(numero)
    return resultado


def main():
    numeros = ler_numeros(20)
    print("Lista original:", numeros)
    print("Sem repetidos:", remover_repetidos(numeros))


if __name__ == "__main__":
    main()
