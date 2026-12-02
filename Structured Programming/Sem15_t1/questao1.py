def para_celsius(temperatura):
    valor, escala = temperatura

    if escala == 'C':
        return valor
    else:
        return (valor - 32) * (5 / 9)


def maior_temperatura(temp1, temp2):
    celsius1 = para_celsius(temp1)
    celsius2 = para_celsius(temp2)

    if celsius1 >= celsius2:
        return temp1
    else:
        return temp2


def ler_temperatura():
    temperatura = float(input().strip())
    escala = input().strip().upper()[0]

    return (temperatura, escala)


def main():
    temp1 = ler_temperatura()
    temp2 = ler_temperatura()

    maior = maior_temperatura(temp1, temp2)

    print(maior)


if __name__ == "__main__":
    main()
