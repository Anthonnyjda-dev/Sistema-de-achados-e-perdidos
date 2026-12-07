"""Serviço que reúne cadastro, busca, devoluções e relatórios."""

from package.buscas import Buscador
from package.devolucoes import Devolucao
from package.objetos import Objeto
from package.relatorios import Relatorios


class SistemaAchadosPerdidos:
    def __init__(self):
        self._objetos = {}
        self._devolucoes = []
        self._proximo_codigo = 1
        self.buscas = Buscador(self._objetos)
        self.relatorios = Relatorios(self._objetos)

    @property
    def objetos(self):
        return tuple(self._objetos.values())

    @property
    def devolucoes(self):
        return tuple(self._devolucoes)

    def cadastrar(self, nome, categoria, descricao, local, data, tipo, responsavel):
        objeto = Objeto(self._proximo_codigo, nome, categoria, descricao,
                        local, data, tipo, responsavel)
        self._objetos[objeto.codigo] = objeto
        self._proximo_codigo += 1
        return objeto

    def obter(self, codigo):
        objeto = self.buscas.por_codigo(codigo)
        if objeto is None:
            raise ValueError("Objeto não encontrado.")
        return objeto

    def remover(self, codigo):
        self.obter(codigo)
        del self._objetos[codigo]

    def registrar_devolucao(self, codigo, recebedor, data):
        objeto = self.obter(codigo)
        if objeto.status == "Devolvido":
            raise ValueError("Esse objeto já foi devolvido.")
        devolucao = Devolucao(codigo, recebedor, data)
        objeto.marcar_devolvido()
        self._devolucoes.append(devolucao)
        return devolucao
