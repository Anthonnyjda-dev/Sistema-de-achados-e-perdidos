"""Entidade que representa um objeto perdido ou encontrado."""

from package.validacoes import validar_data_valor


class Objeto:
    TIPOS = ("perdido", "encontrado")
    STATUS = ("Procurando", "Disponível", "Devolvido")

    def __init__(self, codigo, nome, categoria, descricao, local, data, tipo, responsavel):
        for campo, valor in {
            "nome": nome, "categoria": categoria, "descricao": descricao,
            "local": local, "responsavel": responsavel,
        }.items():
            if not isinstance(valor, str) or not valor.strip():
                raise ValueError(f"{campo.capitalize()} não pode ficar vazio.")
        if not isinstance(tipo, str) or tipo.strip().lower() not in self.TIPOS:
            raise ValueError("Tipo deve ser perdido ou encontrado.")
        if not isinstance(codigo, int) or codigo < 1:
            raise ValueError("Código inválido.")
        validar_data_valor(data)

        self._codigo = codigo
        self.nome = nome.strip()
        self._categoria = categoria.strip()
        self.descricao = descricao.strip()
        self.local = local.strip()
        self.data = data
        self.tipo = tipo.strip().lower()
        self.responsavel = responsavel.strip()
        self._status = "Procurando" if self.tipo == "perdido" else "Disponível"

    @property
    def codigo(self):
        return self._codigo

    @property
    def categoria(self):
        return self._categoria

    @property
    def status(self):
        return self._status

    def atualizar_categoria(self, categoria):
        if not isinstance(categoria, str) or not categoria.strip():
            raise ValueError("Categoria não pode ficar vazia.")
        self._categoria = categoria.strip()

    def atualizar_status(self, status):
        if self._status == "Devolvido":
            raise ValueError("Objeto já devolvido não pode mudar de status.")
        if status not in self.STATUS[:2]:
            raise ValueError("Status inválido.")
        self._status = status

    def marcar_devolvido(self):
        if self._status == "Devolvido":
            raise ValueError("Esse objeto já foi devolvido.")
        self._status = "Devolvido"

    def __str__(self):
        return (f"Código: {self.codigo}\n"
                f"Nome: {self.nome}\n"
                f"Categoria: {self.categoria}\n"
                f"Descrição: {self.descricao}\n"
                f"Local: {self.local}\n"
                f"Data: {self.data}\n"
                f"Tipo: {self.tipo}\n"
                f"Status: {self.status}\n"
                f"Responsável: {self.responsavel}")
