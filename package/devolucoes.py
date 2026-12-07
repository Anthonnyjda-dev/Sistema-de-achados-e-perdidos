"""Registro de quem recebeu um objeto e quando."""

from package.validacoes import validar_data_valor


class Devolucao:
    def __init__(self, codigo_objeto, recebedor, data):
        if not isinstance(recebedor, str) or not recebedor.strip():
            raise ValueError("Nome de quem recebeu não pode ficar vazio.")
        validar_data_valor(data)
        self.codigo_objeto = codigo_objeto
        self.recebedor = recebedor.strip()
        self.data = data

    def __str__(self):
        return (f"Código do objeto: {self.codigo_objeto}\n"
                f"Recebido por: {self.recebedor}\n"
                f"Data: {self.data}")
