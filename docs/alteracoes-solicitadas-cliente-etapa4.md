# Registro de mudança — Cancelamento e organização de atendimentos

**Data do registro:** 13/12/2026  
**Projeto:** Sistema de Gerenciamento de Serviços de Manutenção  
**Origem informada pela equipe:** proposta discutida em conjunto com o cliente.  
**Situação:** implementação em verificação; anexar evidência da conversa/revisão do cliente, caso exista.

## Solicitação

- Disponibilizar três abas de listagem: **Pendentes**, **Concluídos** e **Cancelados**.
- Permitir cancelar serviços pendentes quando o cliente desistir, **sem excluir o cadastro**.
- Permitir reativar um atendimento cancelado quando houver retomada do serviço.
- Não disponibilizar exclusão definitiva: cancelamento preserva os dados do atendimento no histórico.

## Regras e impactos

1. Atendimento `SOLICITADO` ou `EM_EXECUCAO` pode ser cancelado, passando a `CANCELADO`.
2. Atendimento `CONCLUIDO` não pode ser cancelado; atendimento já cancelado não pode ser cancelado de novo.
3. Cancelamento não registra data de conclusão; mantém cliente, descrição, categoria, prioridade e prazo.
4. Atendimento cancelado pode ser reativado, retornando a `EM_EXECUCAO`.
5. Conclusão de atendimento cancelado é bloqueada até a reativação.
6. Abas exibem conjuntos exclusivos, com contadores; a política Strategy mantém a ordenação interna.
7. A exclusão definitiva foi desativada na interface, nas URLs e nos serviços; os registros devem ser preservados.
8. Não é necessária migração de banco: a coluna `estado` já suporta a cadeia `CANCELADO`.

## Critérios de aceitação sugeridos para revisão

- Cancelar um atendimento pendente o remove de Pendentes e o exibe em Cancelados.
- Atualizar a página conserva o estado cancelado.
- Reativar o serviço o devolve a Pendentes sem perder cadastro e prazo.
- Concluídos permanecem exclusivamente na aba Concluídos.
- Cancelar não apaga dados e não é possível excluir definitivamente pela aplicação.

## Registro e rastreabilidade

Alteração proposta e descrita no âmbito da Etapa 4. O relato de que a mudança foi
acordada com o cliente veio da equipe; este arquivo **não substitui ata, aceite assinado
ou evidência do contato**. Registrar data real da conversa, participantes e confirmação
quando houver comprovação. Documentar testes e capturas reais após executar o sistema.

## Ajuste final da decisão

- A equipe decidiu retirar o recurso de exclusão permanente, mantendo **Cancelar serviço** e **Reativar serviço**.
- Justificativa: desistências e retomadas devem manter rastreabilidade do atendimento.
- A rota de exclusão e o caso de uso correspondente foram removidos.
- Registrar a data real e a evidência da validação com o cliente, se disponíveis.
