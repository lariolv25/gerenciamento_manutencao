# LEIAME — Sistema de Gerenciamento de Serviços de Manutenção

**Disciplina:** CSI410 — Engenharia de Software II (UFOP, 2026/2)  
**Grupo:** G06  
**Versão de entrega:** v1.0 (tag a publicar após adicionar este documento à `main`)  
**Repositório:** https://github.com/lariolv25/gerenciamento_manutencao  
**Cliente:** profissional autônomo de serviços de manutenção (sem dados pessoais no repositório)

## 1. Objetivo

Sistema web acadêmico para registrar, acompanhar e organizar solicitações de serviços de manutenção. A interface foi desenvolvida com Python, Django e HTML/CSS, com persistência local em SQLite. Esta versão é destinada à demonstração, com **dados fictícios**.

## 2. Funcionalidades disponíveis

- Cadastrar atendimentos, informando cliente, descrição, categoria, prioridade manual e prazo previsto opcional.
- Ordenar atendimentos por categoria, prioridade manual e ID, com política intercambiável (Strategy).
- Revisar a prioridade manual e alterar ou remover o prazo previsto.
- Concluir serviços, registrando automaticamente a data de conclusão, e reabri-los.
- Visualizar atendimentos em três abas: **Pendentes**, **Concluídos** e **Cancelados**.
- Cancelar serviços pendentes sem excluir seus dados; reativar serviços cancelados.
- Preservar o histórico de atendimentos: a exclusão definitiva foi retirada do fluxo da aplicação.

**Observação:** a ordem de prioridade por categoria (`EMERGENCIAL`, `CORRETIVA`, `PREVENTIVA`, `GERAL`) é uma regra provisória, pendente de validação com o cliente. Não equivale à análise automática de risco, urgência real ou capacidade de trabalho.

## 3. Como instalar e executar

**Pré-requisitos:** Windows com Python 3.13, PowerShell e navegador. É necessário acesso à internet para a primeira instalação das dependências. Não existe endereço público hospedado: o sistema é executado localmente.

Abra o PowerShell na pasta do repositório que contém `manage.py`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Acesse **http://127.0.0.1:8000/** no navegador. Para encerrar o servidor, pressione **Ctrl+C** no terminal.

Se já existir uma pasta `.venv` válida, não é necessário criá-la novamente. O projeto declara `Django==6.1.3` em `requirements.txt`.

## 4. Testes e qualidade

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test tests
```

**Resultado verificado em 13/12/2026:** 53 testes automatizados aprovados, sem falhas, tanto localmente quanto no GitHub Actions (Pull Request #2). O relatório de cobertura do pipeline registrou **88%**, considerando os módulos `apps` medidos pela ferramenta `coverage`.

- Pipeline: https://github.com/lariolv25/gerenciamento_manutencao/actions
- Evolução integrada: https://github.com/lariolv25/gerenciamento_manutencao/pull/2
- O relatório `coverage.xml` está disponível como artefato `cobertura-django` nas execuções do GitHub Actions, enquanto não expirar.

## 5. Roteiro de demonstração

Use nomes e descrições fictícios, por exemplo, `Cliente A` e `Cliente B`.

1. Abrir o sistema e selecionar a aba **Pendentes**.
2. Cadastrar dois atendimentos com categorias e prioridades diferentes.
3. Mostrar a listagem ordenada por categoria e prioridade.
4. Editar a prioridade manual e alterar o prazo previsto de um atendimento.
5. Clicar em **Concluir** e verificar a transferência para a aba **Concluídos**, com data registrada.
6. Reabrir o atendimento e verificar seu retorno para **Pendentes**.
7. Cancelar outro atendimento e verificar a transferência para a aba **Cancelados** sem perder os dados.
8. Reativar o atendimento cancelado e verificar seu retorno para **Pendentes**.

## 6. Organização do código

| Pasta | Responsabilidade |
| --- | --- |
| `apps/atendimentos` | Entidades de domínio, regras e serviços de aplicação |
| `apps/priorizacao` | Políticas de ordenação no padrão Strategy |
| `apps/persistencia` | Modelo Django, migrações e Adapter de persistência |
| `apps/interface_web` | Formulários, views, URLs e integração da interface |
| `templates` e `static` | Páginas HTML e estilos |
| `tests` | Testes automatizados |
| `docs` | Previsão de impacto e registro das mudanças |

## 7. Evoluções e rastreabilidade

- **M01:** concluir/reabrir atendimentos e registrar data de conclusão.
- **M02:** política de priorização por categoria, implementada como variação de Strategy.
- **Evoluções complementares da Etapa 4:** alteração de prazo; abas Pendentes/Concluídos/Cancelados; cancelamento e reativação sem exclusão definitiva, conforme relato da equipe sobre a solicitação do cliente.
- Documentos: `docs/impacto-previsto.md` e `docs/alteracoes-solicitadas-cliente-etapa4.md`.
- Histórico de implementação: commits do Pull Request #2, incluindo previsão de impacto, testes e código.

**Importante:** o registro escrito das mudanças não substitui ata ou evidência documental de aceite do cliente. Não considerar a regra de priorização por categorias como validada definitivamente.

## 8. Limitações

- Aplicação local e acadêmica, sem autenticação, publicação em servidor, gerenciamento de permissões ou preparação para produção.
- Não calcula capacidade diária, conflitos de agenda, prioridade real baseada em risco nem previsão automática de duração.
- Não há integração com WhatsApp, notificações ou relatórios gerenciais.
- O banco SQLite local não deve ser publicado com dados reais de clientes.
- Utilizar somente dados fictícios na apresentação.

## 9. Suporte e contato

Questões acadêmicas e de manutenção podem ser registradas no repositório GitHub, por meio da área **Issues**, caso esteja habilitada, ou encaminhadas à equipe do G06 pelo canal adotado na disciplina.
