def contar_ocorrencias(lista, valor):
    quantidade = 0
    for item in lista:
        if item == valor:
            quantidade += 1
    return quantidade


def ler_lista():
    lista = []
    while True:
        numero = int(input("Número (0 encerra): "))
        if numero == 0:
            break
        lista.append(numero)
    return lista


def main():
    lista = ler_lista()
    valor = int(input("Valor para pesquisar: "))
    print("Lista:", lista)
    print("Valor pesquisado:", valor)
    print("Ocorrências:", contar_ocorrencias(lista, valor))


if __name__ == "__main__":
    main()
