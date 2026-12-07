"""Validação de datas e leitura de entradas do terminal."""

from datetime import date


def validar_data_valor(data):
    """Confere a tupla (dia, mês, ano) usada pelos objetos e devoluções."""
    if not isinstance(data, tuple) or len(data) != 3:
        raise ValueError("Data deve ser uma tupla (dia, mês, ano).")
    try:
        dia, mes, ano = data
        date(ano, mes, dia)
    except (TypeError, ValueError) as erro:
        raise ValueError("Data inválida.") from erro
    if not 2000 <= ano <= 2100:
        raise ValueError("Ano deve estar entre 2000 e 2100.")


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


def validar_data():
    while True:
        data = (ler_inteiro("Digite o dia: "), ler_inteiro("Digite o mês: "),
                ler_inteiro("Digite o ano: "))
        try:
            validar_data_valor(data)
            return data
        except ValueError as erro:
            print(erro)
