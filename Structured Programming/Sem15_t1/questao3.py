def carrega_cidades():
    resultado = []

    with open('cidades.csv', 'r', encoding='utf-8') as arquivo:
        for linha in arquivo:
            uf, ibge, nome, dia, mes, pop = linha.strip().split(';')

            resultado.append(
                (uf, int(ibge), nome, int(dia), int(mes), int(pop))
            )

    return resultado


def filtra_aniversariantes(cidades, dia, mes):
    resultado = []

    for cidade in cidades:
        if cidade[3] == dia and cidade[4] == mes:
            resultado.append(cidade)

    return resultado


def main():
    cidades = carrega_cidades()

    dia = int(input())
    mes = int(input())

    aniversariantes = filtra_aniversariantes(cidades, dia, mes)

    meses = [
        '', 'JANEIRO', 'FEVEREIRO', 'MARÇO', 'ABRIL',
        'MAIO', 'JUNHO', 'JULHO', 'AGOSTO', 'SETEMBRO',
        'OUTUBRO', 'NOVEMBRO', 'DEZEMBRO'
    ]

    print(f'CIDADES QUE FAZEM ANIVERSÁRIO EM {dia} DE {meses[mes]}:')

    for cidade in aniversariantes:
        print(f'{cidade[2]}({cidade[0]})')


if __name__ == "__main__":
    main()
