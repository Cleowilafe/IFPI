def ler_lista(nome, quantidade):
    valores = []
    for i in range(quantidade):
        valor = float(input(f"{nome}[{i}]: ").replace(",", "."))
        valores.append(valor)
    return valores


def calcular_produto_escalar(lista_x, lista_y):
    produto = 0
    for i in range(5):
        produto += lista_x[i] * lista_y[i]
    return produto


def main():
    lista_x = ler_lista("X", 5)
    lista_y = ler_lista("Y", 5)
    print("X:", lista_x)
    print("Y:", lista_y)
    print("Produto escalar:", calcular_produto_escalar(lista_x, lista_y))


if __name__ == "__main__":
    main()
