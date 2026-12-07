"""Interface de terminal do Sistema de Achados e Perdidos."""

from package.sistema import SistemaAchadosPerdidos
from package.validacoes import ler_inteiro, ler_texto, validar_data


class AplicacaoTerminal:
    def __init__(self, sistema=None):
        self.sistema = sistema if sistema is not None else SistemaAchadosPerdidos()

    def exibir_menu(self):
        print("\n===== ACHADOS E PERDIDOS =====")
        for opcao, descricao in (
            (1, "Cadastrar objeto"), (2, "Listar objetos"),
            (3, "Buscar objetos"), (4, "Atualizar objeto"),
            (5, "Remover objeto"), (6, "Registrar devolução"),
            (7, "Listar devoluções"), (8, "Ordenar objetos"),
            (9, "Estatísticas"), (10, "Objetos por categoria"), (0, "Sair"),
        ):
            print(f"{opcao:<2} - {descricao}")

    def listar_objetos(self, objetos):
        if not objetos:
            print("Nenhum objeto encontrado.")
            return
        for objeto in objetos:
            print(objeto)
            print("-" * 35)

    def cadastrar(self):
        nome = ler_texto("Digite o nome do objeto: ")
        categoria = ler_texto("Digite a categoria do objeto: ")
        descricao = ler_texto("Dê uma breve descrição do objeto: ")
        local = ler_texto("Informe o local que foi encontrado/perdido: ")
        tipo = ler_texto("Informe o tipo, perdido ou encontrado: ")
        data = validar_data()
        responsavel = ler_texto("Digite o nome do responsável: ")
        objeto = self.sistema.cadastrar(nome, categoria, descricao, local,
                                        data, tipo, responsavel)
        print(f"Objeto cadastrado! Código: {objeto.codigo}")

    def buscar(self):
        print("\n--- BUSCAR POR ---")
        campos = {1: "codigo", 2: "nome", 3: "categoria", 4: "local",
                  5: "tipo", 6: "status"}
        for opcao, campo in campos.items():
            print(f"{opcao} - {'Código' if campo == 'codigo' else campo.capitalize()}")
        campo = campos.get(ler_inteiro("Escolha o tipo de busca: "))
        if campo is None:
            print("Opção de busca inexistente.")
            return
        if campo == "codigo":
            objeto = self.sistema.buscas.por_codigo(ler_inteiro("Informe o código: "))
            self.listar_objetos([objeto] if objeto else [])
        elif campo == "nome":
            self.listar_objetos(self.sistema.buscas.por_nome(input("Digite o nome: ")))
        else:
            valor = input(f"Digite {campo}: ")
            self.listar_objetos(self.sistema.buscas.por_campo(campo, valor))

    def atualizar(self):
        objeto = self.sistema.obter(ler_inteiro("Informe o código que será atualizado: "))
        opcao = input("O que deseja atualizar? 1:Categoria - 2:Status: ").strip()
        if opcao == "1":
            objeto.atualizar_categoria(input("Informe a nova categoria: "))
            print("Categoria atualizada:", objeto.categoria)
        elif opcao == "2":
            objeto.atualizar_status(input("Informe o novo status: ").strip().capitalize())
            print("Status atualizado:", objeto.status)
        else:
            print("Opção inválida.")

    def remover(self):
        codigo = ler_inteiro("Informe o código que será removido: ")
        self.sistema.obter(codigo)
        resposta = input("Confirmar a remoção: (sim/não) ").strip().lower()
        if resposta == "sim":
            self.sistema.remover(codigo)
            print("Objeto removido com sucesso!")
        elif resposta in ("nao", "não"):
            print("A remoção foi cancelada.")
        else:
            print("Resposta inválida.")

    def registrar_devolucao(self):
        codigo = ler_inteiro("Informe o código do objeto devolvido: ")
        objeto = self.sistema.obter(codigo)
        if objeto.status == "Devolvido":
            raise ValueError("Esse objeto já foi devolvido.")
        recebedor = ler_texto("Nome de quem recebeu: ")
        data = validar_data()
        self.sistema.registrar_devolucao(codigo, recebedor, data)
        print("Devolução registrada com sucesso.")

    def listar_devolucoes(self):
        if not self.sistema.devolucoes:
            print("Nenhuma devolução registrada.")
            return
        print("\n--- DEVOLUÇÕES ---")
        for devolucao in self.sistema.devolucoes:
            print(devolucao)
            print("-" * 35)

    def ordenar(self):
        print("\n--- ORDENAR POR ---")
        campos = {1: "nome", 2: "data", 3: "categoria", 4: "local", 5: "status"}
        for opcao, campo in campos.items():
            print(f"{opcao} - {campo.capitalize()}")
        campo = campos.get(ler_inteiro("Escolha o campo: "))
        if campo is None:
            print("Campo inexistente.")
            return
        self.listar_objetos(self.sistema.relatorios.ordenar(campo))

    def mostrar_estatisticas(self):
        dados = self.sistema.relatorios.estatisticas()
        print("\n--- ESTATÍSTICAS ---")
        for rotulo, chave in (
            ("Total de objetos", "total"), ("Perdidos", "perdidos"),
            ("Encontrados", "encontrados"), ("Procurando", "procurando"),
            ("Disponíveis", "disponiveis"), ("Devolvidos", "devolvidos"),
        ):
            print(f"{rotulo}: {dados[chave]}")

    def mostrar_por_categoria(self):
        categorias = self.sistema.relatorios.por_categoria()
        if not categorias:
            print("Nenhum objeto cadastrado.")
            return
        print("\n--- OBJETOS POR CATEGORIA ---")
        for categoria, quantidade in categorias.items():
            print(f"{categoria.capitalize()}: {quantidade}")

    def executar(self):
        while True:
            self.exibir_menu()
            opcao = ler_inteiro("Escolha uma opção: ")
            try:
                match opcao:
                    case 1: self.cadastrar()
                    case 2: self.listar_objetos(self.sistema.objetos)
                    case 3: self.buscar()
                    case 4: self.atualizar()
                    case 5: self.remover()
                    case 6: self.registrar_devolucao()
                    case 7: self.listar_devolucoes()
                    case 8: self.ordenar()
                    case 9: self.mostrar_estatisticas()
                    case 10: self.mostrar_por_categoria()
                    case 0:
                        print("Sistema encerrado.")
                        break
                    case _: print("Opção inexistente.")
            except ValueError as erro:
                print(erro)


def main():
    AplicacaoTerminal().executar()


if __name__ == "__main__":
    main()
