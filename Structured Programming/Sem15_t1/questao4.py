def carrega_cidades():
    resultado = []

    with open('cidades.csv', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            uf, ibge, nome, dia, mes, pop = linha.strip().split(';')

            resultado.append(
                (uf, int(ibge), nome, int(dia), int(mes), int(pop))
            )

    return resultado


def filtra_populacao(cidades, populacao):
    resultado = []

    for cidade in cidades:
        if cidade[5] > populacao:
            resultado.append(cidade)

    return resultado


def main():
    cidades = carrega_cidades()

    populacao = int(input())

    cidades_filtradas = filtra_populacao(cidades, populacao)

    print(f'CIDADES COM MAIS DE {populacao} HABITANTES:')

    for cidade in cidades_filtradas:
        print(
            f'IBGE: {cidade[1]} - {cidade[2]}({cidade[0]}) '
            f'- POPULAÇÃO: {cidade[5]}'
        )


if __name__ == "__main__":
    main()
