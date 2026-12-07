"""Consultas sobre os objetos cadastrados."""


class Buscador:
    def __init__(self, objetos):
        self._objetos = objetos

    def por_codigo(self, codigo):
        return self._objetos.get(codigo)

    def por_nome(self, nome):
        termo = nome.strip().lower()
        resultados = []
        for objeto in self._objetos.values():
            if termo in objeto.nome.lower():
                resultados.append(objeto)
        return resultados

    def por_campo(self, campo, valor):
        if campo not in ("categoria", "local", "tipo", "status"):
            raise ValueError("Campo de busca inválido.")
        termo = valor.strip().lower()
        resultados = []
        for objeto in self._objetos.values():
            if campo == "categoria":
                texto_objeto = objeto.categoria
            elif campo == "local":
                texto_objeto = objeto.local
            elif campo == "tipo":
                texto_objeto = objeto.tipo
            else:
                texto_objeto = objeto.status
            if texto_objeto.lower() == termo:
                resultados.append(objeto)
        return resultados
