"""Ordenação e estatísticas do catálogo."""

class Relatorios:
    CAMPOS_ORDENACAO = ("nome", "data", "categoria", "local", "status")

    def __init__(self, objetos):
        self._objetos = objetos

    def ordenar(self, campo):
        if campo not in self.CAMPOS_ORDENACAO:
            raise ValueError("Campo de ordenação inválido.")
        ordenados = list(self._objetos.values())
        for i in range(len(ordenados)):
            for j in range(len(ordenados) - 1 - i):
                primeiro = ordenados[j]
                segundo = ordenados[j + 1]
                if campo == "data":
                    valor_primeiro = (primeiro.data[2], primeiro.data[1], primeiro.data[0])
                    valor_segundo = (segundo.data[2], segundo.data[1], segundo.data[0])
                elif campo == "nome":
                    valor_primeiro = primeiro.nome.lower()
                    valor_segundo = segundo.nome.lower()
                elif campo == "categoria":
                    valor_primeiro = primeiro.categoria.lower()
                    valor_segundo = segundo.categoria.lower()
                elif campo == "local":
                    valor_primeiro = primeiro.local.lower()
                    valor_segundo = segundo.local.lower()
                else:
                    valor_primeiro = primeiro.status.lower()
                    valor_segundo = segundo.status.lower()
                if valor_primeiro > valor_segundo:
                    ordenados[j], ordenados[j + 1] = segundo, primeiro
        return ordenados

    def estatisticas(self):
        dados = {"total": len(self._objetos), "perdidos": 0,
                 "encontrados": 0, "procurando": 0,
                 "disponiveis": 0, "devolvidos": 0}
        for objeto in self._objetos.values():
            if objeto.tipo == "perdido":
                dados["perdidos"] += 1
            else:
                dados["encontrados"] += 1
            if objeto.status == "Procurando":
                dados["procurando"] += 1
            elif objeto.status == "Disponível":
                dados["disponiveis"] += 1
            else:
                dados["devolvidos"] += 1
        return dados

    def por_categoria(self):
        categorias = {}
        for objeto in self._objetos.values():
            categoria = objeto.categoria.lower()
            if categoria not in categorias:
                categorias[categoria] = 0
            categorias[categoria] += 1
        return categorias
