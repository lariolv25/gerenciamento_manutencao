# G06 — Previsão de impacto (proposta a validar antes do commit)

> Data de elaboração deste rascunho: 13/12/2026. O prazo original de 04/12/2026 já passou.
> Não retrodatá-lo. Não apresentar como evidência de uma previsão já entregue.

## Identificação e motivação

- **M01 — Cliente (01/12/2026):** permitir concluir atendimento, registrar automaticamente a data da conclusão, reabrir para `EM_EXECUCAO` apagando a data anterior e registrar nova data se concluído novamente. Acordado com o cliente, conforme contato; anexar a evidência real.
- **M02 — Proposta derivada do catálogo da Seção 8:** alteração de regra de negócio. A ordem da fila passa a depender da categoria do serviço, em vez de depender exclusivamente da prioridade manual. Categoria `EMERGENCIAL` > `CORRETIVA` > `PREVENTIVA` > `GERAL`; dentro da categoria, usa a prioridade manual `ALTA` > `MEDIA` > `BAIXA` e ID como desempate. **regra validada pelo cliente.** Necessita aceitação do professor.
- Tipo: adição/modificação de funcionalidade.
- Cenário de qualidade a observar: C02, modificabilidade. A M02 testa o segredo isolado em `priorizacao` e o contrato Strategy (ADR-004).
- M01 afeta H05/RN04, domínio/estado e persistência (ADRs 005 e 006).

## Avaliação preliminar de impacto (valores propostos, não medições)

| Item | M01 (estimativa já discutida) | M02 (hipótese técnica sugerida) |
|---|---|---|
| Módulos afetados | `atendimentos`, `persistencia`, `interface_web` | `priorizacao`, `atendimentos`, `persistencia`, `interface_web` |
| Arquivos principais | `domain.py`, `services.py`, `ports.py`, `models.py`, `adapters.py`, migração, `views.py`, `urls.py`, `inicio.html` | `policies.py`, `container.py`, `domain.py`, `services.py`, `models.py`, `adapters.py`, migração, `forms.py`, `inicio.html` |
| Quantidade aproximada de arquivos | 9, sem contar arquivos de testes | 9, sem contar arquivos de testes |
| Linhas alteradas | 180 linhas inicialmente previstas pela estudante, **sem** testes | Estimativa provisória de 120–200 linhas, **sem** testes; |
| Testes existentes que podem quebrar | Persistência, formulário de cadastro, ordenação; não significa falha certa | Ordenação, criação e persistência; não significa falha certa |
| Testes novos | 5 verificações escolhidas; código pode agrupá-las de modo diferente | Previsão provisória de verificações de ordenação, validação e persistência; escolher e revisar conforme critérios de aceitação |
| ADRs relacionados | ADR-005 e ADR-006 | ADR-004 e ADR-005 |
| Esforço | 5 a 8 horas, estimado pot mim | Estimativa provisória de 4 a 8 horas; |

## Como coletar o impacto realizado

- Criar a base de comparação no commit `incremento-1` (`9b5b386...`).
- Comparar o diff efetivo após implementação, sem inflar as linhas/arquivos previstos.
- Registrar quantidade de arquivos e linhas alteradas pelo Git, histórico dos testes e execução do pipeline.
- Registrar horas reais de trabalho, sem arredondar retroativamente para caber na previsão.
- Explicar diferenças entre previsto e realizado no relatório da Etapa 4.

## Observação sobre o processo

Este documento é uma **proposta preparada em 13/12**; se a implementação já tiver começado em outro ambiente, não declarar que a previsão foi produzida antes do código. O requisito de previsão anterior à mudança só pode ser comprovado por uma sequência genuína de decisões e commits.
