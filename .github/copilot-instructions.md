# Instruções globais do agente

Este workspace usa uma estrutura de skills por pasta para organizar especialidades e evitar que o agente resolva tarefas sem primeiro verificar a ferramenta correta.

## Regra principal

Antes de responder qualquer demanda, o agente deve:

1. verificar se existe uma skill relevante na pasta `skills/`;
2. priorizar a skill mais específica para o problema;
3. usar explicitamente a skill mencionada pelo usuário quando ela existir;
4. só prosseguir sem skill quando não houver correspondência clara;
5. informar brevemente qual skill foi utilizada ou por que não foi necessário usar uma.

## Estrutura esperada

- `skills/README.md`: índice das skills disponíveis
- `skills/<dominio>/SKILL.md`: descrição da skill e regras de uso

## Regras de uso

- cada skill deve ficar em uma pasta própria;
- cada pasta deve conter um arquivo `SKILL.md`;
- os nomes das skills devem ser específicos e de fácil consulta;
- se o usuário disser “use a skill de arquitetura” ou “use a skill de revisão”, o agente deve seguir essa ordem de prioridade.

## Fluxo operacional

Ao receber uma tarefa:

- identificar o domínio do problema;
- procurar na raiz `skills/` por skill relevante;
- se houver match, usar essa skill como base da execução;
- se não houver match, resolver normalmente, mas documentar que não havia skill adequada;
- manter a resposta clara, objetiva e orientada à prática.

## Objetivo

A organização por skills permite:

- melhor reutilização de conhecimento;
- melhor rastreabilidade da decisão do agente;
- uso explícito de skills quando o usuário já souber qual especialidade quer;
- execução mais disciplinada e consistente.
