# Sistema de Gerenciamento de Serviços de Manutenção — G06

Projeto acadêmico de **Engenharia de Software II (CSI410 — UFOP, 2026/2)**, implementado com **Python, Django 6.1.3, SQLite e HTML/CSS**.

O sistema permite cadastrar, priorizar e acompanhar serviços de manutenção, com histórico de conclusão e cancelamento. Esta é uma aplicação **local para demonstração com dados fictícios**, não um produto pronto para uso em produção.

## Funcionalidades

- Cadastro de serviços com categoria, prioridade manual e prazo previsto.
- Priorização por categoria e prioridade manual utilizando o padrão **Strategy**.
- Edição de prioridade e de prazo.
- Conclusão e reabertura de atendimentos, com data de conclusão.
- Abas **Pendentes**, **Concluídos** e **Cancelados**.
- Cancelamento e reativação de serviços preservando os dados; sem exclusão definitiva.

**Nota:** a ordem das categorias é provisória e depende de validação com o cliente. Não existe cálculo automático de risco, duração ou capacidade diária.

## Executar localmente

No terminal, dentro da pasta que contém `manage.py`:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Acesse http://127.0.0.1:8000/.

## Testes e cobertura

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py test tests
```

Na integração da Etapa 4, foram **53 testes aprovados**, com **88% de cobertura** dos módulos `apps` no GitHub Actions.

- [GitHub Actions](https://github.com/lariolv25/gerenciamento_manutencao/actions)
- [Pull Request #2 — Etapa 4](https://github.com/lariolv25/gerenciamento_manutencao/pull/2)

## Arquitetura

| Módulo | Responsabilidade |
| --- | --- |
| `apps/atendimentos` | Domínio, serviços e contratos |
| `apps/priorizacao` | Políticas de prioridade (Strategy) |
| `apps/persistencia` | SQLite, migrações e Adapter |
| `apps/interface_web` | Forms, views, URLs e integração |
| `templates`, `static` | Interface web |
| `tests` | Testes automatizados |
| `docs` | Registro da evolução |

## Documentação e entrega

Veja o [LEIAME.md](LEIAME.md) para instalação detalhada, roteiro de demonstração, testes, limitações e rastreabilidade das mudanças.

As alterações da Etapa 4 são documentadas em `docs/impacto-previsto.md` e `docs/alteracoes-solicitadas-cliente-etapa4.md`.

## Limitações

Sem autenticação, hospedagem pública, gestão de capacidade, alertas de conflitos ou priorização automática por risco. Não utilizar dados reais de clientes.
