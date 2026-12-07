import unittest

from package.sistema import SistemaAchadosPerdidos


class SistemaTestes(unittest.TestCase):
    def setUp(self):
        self.sistema = SistemaAchadosPerdidos()

    def cadastrar(self, nome="Chave", data=(1, 10, 2026), tipo="encontrado"):
        return self.sistema.cadastrar(nome, "Pessoal", "Azul", "Biblioteca",
                                     data, tipo, "Ana")

    def test_codigo_unico_mesmo_apos_remocao(self):
        primeiro = self.cadastrar()
        segundo = self.cadastrar()
        self.sistema.remover(primeiro.codigo)
        terceiro = self.cadastrar()
        self.assertEqual((primeiro.codigo, segundo.codigo, terceiro.codigo), (1, 2, 3))

    def test_validacao_nao_consume_codigo(self):
        with self.assertRaises(ValueError):
            self.cadastrar(nome=" ")
        with self.assertRaises(ValueError):
            self.cadastrar(data=(31, 2, 2026))
        self.assertEqual(self.cadastrar().codigo, 1)

    def test_busca_e_ordenacao(self):
        segundo = self.cadastrar("Carteira", (2, 1, 2026))
        primeiro = self.cadastrar("CHAVE", (31, 12, 2025), "perdido")
        self.assertEqual(self.sistema.buscas.por_nome("chav"), [primeiro])
        self.assertEqual(self.sistema.buscas.por_campo("local", " biblioteca "),
                         [segundo, primeiro])
        self.assertEqual(self.sistema.relatorios.ordenar("data"), [primeiro, segundo])

    def test_devolucao_atualiza_estatisticas_e_impede_duplicidade(self):
        objeto = self.cadastrar()
        with self.assertRaises(ValueError):
            self.sistema.registrar_devolucao(objeto.codigo, " ", (2, 10, 2026))
        self.assertEqual(objeto.status, "Disponível")
        self.sistema.registrar_devolucao(objeto.codigo, " Bruno ", (2, 10, 2026))
        self.assertEqual(objeto.status, "Devolvido")
        self.assertEqual(self.sistema.devolucoes[0].recebedor, "Bruno")
        self.assertEqual(self.sistema.relatorios.estatisticas()["devolvidos"], 1)
        with self.assertRaises(ValueError):
            self.sistema.registrar_devolucao(objeto.codigo, "Bruno", (3, 10, 2026))
        with self.assertRaises(ValueError):
            objeto.atualizar_status("Disponível")
        self.assertEqual(len(self.sistema.devolucoes), 1)

    def test_atualizacao_e_categoria(self):
        objeto = self.cadastrar(tipo="perdido")
        self.assertEqual(objeto.status, "Procurando")
        objeto.atualizar_categoria(" Documentos ")
        self.assertEqual(self.sistema.relatorios.por_categoria(), {"documentos": 1})
        with self.assertRaises(ValueError):
            objeto.atualizar_categoria("")
        with self.assertRaises(ValueError):
            self.sistema.obter(999)


if __name__ == "__main__":
    unittest.main()
