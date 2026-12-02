def converter(temperatura, escala_destino):
    valor, escala_origem = temperatura

    if escala_origem == escala_destino:
        return valor
    elif escala_origem == 'C' and escala_destino == 'F':
        return (valor * (9 / 5)) + 32
    else:
        return (valor - 32) * (5 / 9)


def somar_temperaturas(temp1, temp2):
    valor1 = converter(temp1, temp2[1])
    valor2 = temp2[0]

    resultado = round(valor1 + valor2, 4)

    return (resultado, temp2[1])


def ler_temperatura():
    valor = float(input().strip())
    escala = input().strip().upper()[0]

    return (valor, escala)


def main():
    temp1 = ler_temperatura()
    temp2 = ler_temperatura()

    resultado = somar_temperaturas(temp1, temp2)

    print(resultado)


if __name__ == "__main__":
    main()
