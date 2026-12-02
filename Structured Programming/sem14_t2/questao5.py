def ler_lista(nome, quantidade):
    lista = []
    for i in range(quantidade):
        lista.append(int(input(f"{nome}[{i}]: ")))
    return lista


def unir_listas(lista_a, lista_b):
    uniao = []
    for item in lista_a:
        if item not in uniao:
            uniao.append(item)
    for item in lista_b:
        if item not in uniao:
            uniao.append(item)
    return uniao


def main():
    lista_a = ler_lista("A", 10)
    lista_b = ler_lista("B", 10)
    print("A:", lista_a)
    print("B:", lista_b)
    print("União sem repetidos:", unir_listas(lista_a, lista_b))


if __name__ == "__main__":
    main()
