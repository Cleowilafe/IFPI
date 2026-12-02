def ler_lista(nome, quantidade):
    lista = []
    for i in range(quantidade):
        lista.append(int(input(f"{nome}[{i}]: ")))
    return lista


def somar_listas(lista_a, lista_b):
    lista_c = []
    for i in range(20):
        lista_c.append(lista_a[i] + lista_b[i])
    return lista_c


def main():
    lista_a = ler_lista("A", 20)
    lista_b = ler_lista("B", 20)
    print("A:", lista_a)
    print("B:", lista_b)
    print("C:", somar_listas(lista_a, lista_b))


if __name__ == "__main__":
    main()
