def comprimento(lista):
    quantidade = 0
    for item in lista:
        quantidade += 1
    return quantidade


def inverter(lista):
    resultado = []
    indice = comprimento(lista) - 1
    while indice >= 0:
        resultado.append(lista[indice])
        indice -= 1
    return resultado


def minimo(lista):
    menor = lista[0]
    for item in lista:
        if item < menor:
            menor = item
    return menor


def maximo(lista):
    maior = lista[0]
    for item in lista:
        if item > maior:
            maior = item
    return maior


def soma(lista):
    total = 0
    for item in lista:
        total += item
    return total


def ler_lista():
    lista = []
    while True:
        valor = int(input("Número (0 encerra): "))
        if valor == 0:
            break
        lista.append(valor)
    return lista


def main():
    lista = ler_lista()
    print("Lista:", lista)
    if comprimento(lista) == 0:
        print("Lista vazia.")
        return
    print("Comprimento:", comprimento(lista))
    print("Invertida:", inverter(lista))
    print("Mínimo:", minimo(lista))
    print("Máximo:", maximo(lista))
    print("Soma:", soma(lista))


if __name__ == "__main__":
    main()
