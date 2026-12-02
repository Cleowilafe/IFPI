def ler_reais(quantidade):
    numeros = []
    for i in range(quantidade):
        valor = float(input(f"Número {i + 1}: ").replace(",", "."))
        numeros.append(valor)
    return numeros


def analisar_lista(lista):
    negativos = 0
    soma_positivos = 0
    for numero in lista:
        if numero < 0:
            negativos += 1
        elif numero > 0:
            soma_positivos += numero
    return negativos, soma_positivos


def main():
    numeros = ler_reais(10)
    negativos, positivos = analisar_lista(numeros)
    print("Lista:", numeros)
    print("Quantidade de negativos:", negativos)
    print("Soma dos positivos:", positivos)


if __name__ == "__main__":
    main()
