# Sistema de Achados e Perdidos

Aplicação de terminal em Python para cadastrar, buscar e devolver objetos perdidos ou encontrados. Esta versão usa programação orientada a objetos (POO) e segue as regras do documento em `docs/Divisao_de_Tarefas_Achados_e_Perdidos 2.pdf`.

## Executar

Requer Python 3.10 ou superior. Não há dependências externas.

```bash
python3 main.py
```

Os dados ficam em memória enquanto o programa está aberto.

## Organização das classes

| Arquivo | Classe | Responsabilidade |
| --- | --- | --- |
| `package/objetos.py` | `Objeto` | Dados, validação e mudanças de categoria/status de um objeto. |
| `package/devolucoes.py` | `Devolucao` | Dados de quem recebeu e quando. |
| `package/sistema.py` | `SistemaAchadosPerdidos` | Cadastro, códigos únicos, remoção e devolução. |
| `package/buscas.py` | `Buscador` | Busca por código, nome parcial, categoria, local, tipo e status. |
| `package/relatorios.py` | `Relatorios` | Ordenação, estatísticas e contagem por categoria. |
| `main.py` | `AplicacaoTerminal` | Menu e interação com o usuário. |

`package/validacoes.py` contém as funções de leitura do terminal e a validação de datas usada pelas duas classes do domínio.

O projeto usa os conceitos da aula: `__init__` e `self` para criar objetos, métodos para mudar seu estado, `__str__` para exibi-los, `_atributo` com `@property` para consultar dados protegidos, `raise ValueError` para avisar entradas inválidas e composição em `SistemaAchadosPerdidos`. Não há herança porque os objetos perdidos e encontrados compartilham os mesmos dados e regras, variando apenas no tipo e no status inicial.

## Regras mantidas

- Cada cadastro recebe um código crescente que não é reutilizado após remoção.
- Um objeto perdido começa como `Procurando`; um encontrado, como `Disponível`.
- A entrega registra recebedor e data, muda o status para `Devolvido` e impede nova entrega.
- Datas usam tuplas `(dia, mês, ano)` e são validadas como datas reais entre 2000 e 2100.
- Buscas por nome aceitam trechos e ignoram diferença entre maiúsculas e minúsculas.

## Usar as classes diretamente

```python
from package.sistema import SistemaAchadosPerdidos

sistema = SistemaAchadosPerdidos()
objeto = sistema.cadastrar("Chave", "Pessoal", "Chave azul", "Biblioteca",
                           (7, 12, 2026), "encontrado", "Ana")
print(sistema.buscas.por_nome("cha"))
sistema.registrar_devolucao(objeto.codigo, "Bruno", (8, 12, 2026))
print(sistema.relatorios.estatisticas())
```

## Testes

```bash
python3 -m unittest discover -s tests -v
```
