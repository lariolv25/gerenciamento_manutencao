# Leia-me — Sistema de Gerenciamento de Serviços de Manutenção

**Disciplina:** CSI410 - Engenharia de Software II (UFOP, 2026/2)
**Projeto:** individual — identificação acadêmica: G06
**Responsável:** Larissa Kethen Gonçalves Oliveira
**Cliente:** profissional autônomo de manutenção — Geraldo Palmeira Brasil
**Repositório:** https://github.com/lariolv25/gerenciamento_manutencao
**Release:** v1.0
**Branch consultada:** `main`, commit `d4422ff` (14/12/2026)

## 1. Objetivo

Protótipo web acadêmico para registrar, acompanhar e organizar
solicitações de serviços de manutenção. A aplicação utiliza Python,
Django 6.1.3, HTML/CSS e SQLite. É destinada à demonstração local e
utiliza somente dados fictícios.

## 2. Funcionalidades disponíveis

- Cadastrar atendimentos com descrição, categoria, prioridade manual e
  prazo previsto opcional.
- Ordenar atendimentos por categoria, prioridade manual e identificador.
- Editar a prioridade manual e o prazo previsto.
- Concluir atendimentos, registrar a data de conclusão e reabrir serviços.
- Visualizar atendimentos nas abas Pendentes, Concluídos e Cancelados.
- Cancelar serviços sem excluir o cadastro e reativar serviços cancelados.
- Preservar o histórico de atendimentos.

**Regra provisória:** a ordem de categorias `EMERGENCIAL`, `CORRETIVA`,
`PREVENTIVA` e `GERAL` ainda depende de validação específica. Ela não
equivale a cálculo automático de risco, urgência real ou capacidade de
trabalho.

## 3. Arquitetura

- `apps/atendimentos`: entidades de domínio, validações e serviços de
  aplicação.
- `apps/priorizacao`: políticas de ordenação que usam o padrão Strategy.
- `apps/persistencia`: modelos, migrações e adaptador para o Django ORM.
- `apps/interface_web`: formulários, views, URLs e integração da interface.
- `apps/planejamento`: estrutura reservada para capacidade e estimativas;
  essas funções ainda não estão implementadas.
- `tests`: testes automatizados.

## 4. Instalação e execução no Windows

**Pré-requisitos:** Windows, Python compatível com as dependências do
projeto, PowerShell e um navegador. É necessário ter acesso à internet para
instalar as dependências na primeira execução.

Abra o PowerShell na pasta que contém `manage.py` e execute:

``` powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Acesse `http://127.0.0.1:8000/`. Para encerrar o servidor, pressione
`Ctrl+C` no terminal.

Não existe endereço público hospedado. A aplicação é executada
localmente.

## 5. Como executar os testes

``` powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test tests
```

**Resultados documentados:**

- Release `v1.0`: 53 testes automatizados aprovados e 88% de cobertura
  de comandos dos módulos `apps`.
- Branch `main`: execução do GitHub Actions em 14/12/2026, com 54 testes
  aprovados e 88% de cobertura. O teste C03 foi acrescentado depois da
  criação da tag `v1.0`.
- Pipeline: <https://github.com/lariolv25/gerenciamento_manutencao/actions>

## 6. Roteiro sugerido para demonstração

Utilize somente registros fictícios.

1. Abrir a aba Pendentes.
2. Cadastrar dois atendimentos com categorias e prioridades diferentes.
3. Conferir a ordenação da lista.
4. Editar a prioridade e o prazo de um atendimento.
5. Concluir o atendimento e conferir a aba Concluídos e a data registrada.
6. Reabrir o atendimento e conferir se ele voltou para Pendentes.
7. Cancelar outro atendimento e conferir a aba Cancelados, verificando se
   os dados foram preservados.
8. Reativar o atendimento cancelado.

## 7. Mudanças e evidências

- **M01:** conclusão e reabertura, com registro e remoção da data de
  conclusão ao reabrir o atendimento.
- **M02:** política provisória de ordenação por categoria, implementada
  com o padrão Strategy.
- **Evoluções complementares:** edição de prazo, abas por estado,
  cancelamento e reativação.
- Pull Request #1: <https://github.com/lariolv25/gerenciamento_manutencao/pull/1>
- Pull Request #2: <https://github.com/lariolv25/gerenciamento_manutencao/pull/2>
- Release `v1.0`: <https://github.com/lariolv25/gerenciamento_manutencao/releases/tag/v1.0>
- Template 24 M01: `docs/Template_24_M01.pdf`

## 8. Limitações conhecidas

- Protótipo acadêmico local, sem autenticação, controle de acesso ou
  implantação em produção.
- Não há integração com WhatsApp, pagamentos, notificações ou suporte a
  múltiplos técnicos.
- Não há cálculo automático de risco, duração, capacidade diária,
  conflitos ou alertas de sobrecarga.
- A ordem de prioridade por categoria ainda não foi validada
  especificamente pelo cliente.
- A demonstração ao cliente em 14/12/2026 ocorreu por compartilhamento de
  tela. O cliente aprovou a interface e gostou da usabilidade percebida,
  mas não executou as tarefas de forma autônoma. Essa avaliação não
  substitui um teste prático independente.
- Utilize exclusivamente dados fictícios.

## 9. Contato e manutenção

O repositório no GitHub contém o código, os registros de evolução e as
instruções de execução. Este protótipo foi desenvolvido para fins
acadêmicos e não há garantia de manutenção posterior.
