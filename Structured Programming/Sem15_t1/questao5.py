def carrega_cidades():
    resultado = []

    with open('cidades.csv', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            uf, ibge, nome, dia, mes, pop = linha.strip().split(';')

            resultado.append(
                (uf, int(ibge), nome, int(dia), int(mes), int(pop))
            )

    return resultado


def filtra_cidades(cidades, mes, populacao):
    resultado = []

    for cidade in cidades:
        if cidade[4] == mes and cidade[5] > populacao:
            resultado.append(cidade)

    return resultado


def main():
    cidades = carrega_cidades()

    mes = int(input())
    populacao = int(input())

    cidades_filtradas = filtra_cidades(cidades, mes, populacao)

    meses = [
        '', 'janeiro', 'fevereiro', 'março', 'abril',
        'maio', 'junho', 'julho', 'agosto', 'setembro',
        'outubro', 'novembro', 'dezembro'
    ]

    print(
        f'CIDADES COM MAIS DE {populacao} HABITANTES '
        f'E ANIVERSÁRIO EM {meses[mes].upper()}:'
    )

    for cidade in cidades_filtradas:
        print(
            f'{cidade[2]}({cidade[0]}) tem {cidade[5]} habitantes '
            f'e faz aniversário em {cidade[3]} de {meses[mes]}.'
        )


if __name__ == "__main__":
    main()
