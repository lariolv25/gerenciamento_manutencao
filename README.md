# Sistema de Gerenciamento de Serviços de Manutenção — G06

Protótipo acadêmico local em **Python / Django 6.1.3 / SQLite**, desenvolvido para CSI410 — Engenharia de Software II (UFOP), com dados fictícios.

## Implementado nesta versão de trabalho

- Cadastro de atendimento fictício, com nome, serviço, categoria, prioridade manual e prazo opcional.
- Listagem ordenada por **categoria do serviço**, depois prioridade manual e ID.
- Revisão da prioridade manual com validação.
- Conclusão do atendimento com registro de data e reabertura para `EM_EXECUCAO`, limpando a antiga data.
- Persistência via Adapter e testes automatizados.

**Importante:** a regra de categorias (`EMERGENCIAL`, `CORRETIVA`, `PREVENTIVA`, `GERAL`) é uma proposta de evolução a validar com o professor/cliente. Não corresponde a uma classificação automática de risco ou tempo.

## Instalação e execução (Windows/PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test tests -v 2
.\.venv\Scripts\python.exe manage.py runserver
```

Acesse <http://127.0.0.1:8000/>. Para conferir se o modelo e as migrações estão sincronizados:

```powershell
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
```

## Módulos e arquitetura

| Módulo | Responsabilidade |
|---|---|
| `apps/atendimentos` | Domínio, casos de uso e porta do repositório |
| `apps/priorizacao` | Strategy com políticas `PrioridadeManual` e `PrioridadePorCategoria` |
| `apps/persistencia` | Modelos SQLite, migrações e Adapter do Django ORM |
| `apps/interface_web` | Formulários, rotas, páginas HTML e injeção da política |
| `apps/planejamento` | Estrutura reservada para capacidade; ainda não implementada |

## Mudanças e evidências

- **M01:** conclusão/reabertura com data de conclusão (solicitação do cliente de 01/12, conforme relato da estudante).
- **M02:** alteração de regra de negócio derivada do catálogo da Seção 8, com ordenação por categoria.
- Previsão: `docs/impacto-previsto.md` (registrar a data real, sem retroagir).
- Testes novos: `tests/test_evolucao.py`.
- Histórico anterior de TDD: PR #1; não confundir com uma nova execução de TDD da Etapa 4.

## Limitações

- Uso **local, protótipo**, com `DEBUG=True` somente para desenvolvimento. Não publicar como sistema de produção.
- Sem autenticação, hospedagem, cálculo de capacidade/alerta, estimativa de prazo ou prioridade automática por riscos reais.
- Não usar dados reais de clientes; os dados apresentados devem ser fictícios.
- Revisar a regra de categorias e os critérios de aceitação com o cliente/professor antes de considerar a mudança validada.

O LEIAME da entrega está na raiz do repositório após aplicar a etapa `release` do pacote. A tag `v1.0` deve ser criada **somente após testes aprovados e integração da branch principal**.
