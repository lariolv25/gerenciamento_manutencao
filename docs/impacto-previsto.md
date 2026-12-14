# G06 — Registro documental de estimativas de impacto (rascunho de 13/12/2026)

> Este rascunho foi elaborado em 13/12/2026, depois do prazo de 04/12/2026 e da implementação das mudanças. Seus valores são estimativas documentadas posteriormente, **não uma previsão entregue antes da codificação**. Não retrodatá-lo.

## Identificação e motivação

- **M01 — Funcionalidade implementada (origem não comprovada):** permitir concluir atendimento, registrar automaticamente a data da conclusão, reabrir para `EM_EXECUCAO` apagando a data anterior e registrar nova data se concluído novamente. **Não atribuir essa solicitação ao cliente em 01/12/2026**, pois o contato confirmado nessa data tratou da edição da prioridade de um atendimento já cadastrado.
- **M02 — Proposta derivada do catálogo da Seção 8:** alteração de regra de negócio. A ordem da fila passa a depender da categoria do serviço, em vez de depender exclusivamente da prioridade manual. Categoria `EMERGENCIAL` > `CORRETIVA` > `PREVENTIVA` > `GERAL`; dentro da categoria, usa a prioridade manual `ALTA` > `MEDIA` > `BAIXA` e ID como desempate. **Regra provisória de demonstração, sem validação específica pelo cliente.** Sua origem é uma proposta técnica baseada no catálogo da Seção 8; não há confirmação de aprovação pelo professor.
- Tipo: adição/modificação de funcionalidade.
- Cenário de qualidade a observar: C02, modificabilidade. A M02 testa o segredo isolado em `priorizacao` e o contrato Strategy (ADR-004).
- M01 afeta H05/RN04, domínio/estado e persistência (ADRs 005 e 006).

## Estimativas documentadas em 13/12/2026 (não medições nem previsão pré-implementação)

| Item | M01 (estimativa já discutida) | M02 (hipótese técnica sugerida) |
|---|---|---|
| Módulos afetados | `atendimentos`, `persistencia`, `interface_web` | `priorizacao`, `atendimentos`, `persistencia`, `interface_web` |
| Arquivos principais | `domain.py`, `services.py`, `ports.py`, `models.py`, `adapters.py`, migração, `views.py`, `urls.py`, `inicio.html` | `policies.py`, `container.py`, `domain.py`, `services.py`, `models.py`, `adapters.py`, migração, `forms.py`, `inicio.html` |
| Quantidade aproximada de arquivos | 9, sem contar arquivos de testes | 9, sem contar arquivos de testes |
| Linhas alteradas | 180 linhas registradas como estimativa, **sem** testes | Estimativa provisória de 120–200 linhas, **sem** testes |
| Testes existentes que podem quebrar | Persistência, formulário de cadastro, ordenação; não significa falha certa | Ordenação, criação e persistência; não significa falha certa |
| Testes novos | 5 verificações indicadas no rascunho; código pode agrupá-las de modo diferente | Previsão provisória de verificações de ordenação, validação e persistência; critérios devem ser confirmados pela responsável |
| ADRs relacionados | ADR-005 e ADR-006 | ADR-004 e ADR-005 |
| Esforço | 5 a 8 horas (estimativa retrospectiva do rascunho; tempo real não cronometrado) | 4 a 8 horas (estimativa retrospectiva do rascunho; tempo real não cronometrado) |

## Como conferir o impacto realizado

- Usar a tag `incremento-1` como base de comparação.
- Comparar o diff efetivo após implementação, distinguindo o conjunto da evolução das alterações de cada mudança.
- Registrar quantidade de arquivos e linhas alteradas pelo Git, histórico dos testes e execução do pipeline.
- Registrar horas reais de trabalho somente quando efetivamente medidas.
- Explicar diferenças entre previsto e realizado no relatório da Etapa 4, em avaliação de autoria da responsável.

## Observação sobre o processo

Este documento é um **registro retrospectivo preparado em 13/12/2026**, quando as mudanças já haviam sido implementadas. Não representa o atendimento ao requisito de previsão anterior à mudança. A distinção entre estimativas e medições reais deve ser preservada no relatório da Etapa 4.

### Contatos confirmados com o cliente

- **01/12/2026:** pedido de editar a prioridade de atendimentos existentes; não se tratou de conclusão ou reabertura.
- **13/12/2026:** sugestões de abas Pendentes, Concluídos e Cancelados, cancelamento sem exclusão permanente e reativação. O retorno positivo após apresentação por imagens foi informal; não equivale a um teste prático ou aceite formal assinado.
