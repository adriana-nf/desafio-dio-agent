# DIO Agent — Especialização em Análise de Vulnerabilidades

Projeto desenvolvido como desafio final do bootcamp **Santander - Cibersegurança do Zero à Prática**, da DIO.

O objetivo foi evoluir o [DIO Agent](https://github.com/digitalinnovationone/dio-agent), criando uma especialização voltada à análise de vulnerabilidades e à orientação de boas práticas de segurança.

Por meio da criação de uma nova skill, um arquivo de conhecimento e ajustes na persona do agente, o projeto busca transformar o DIO Agent em um mentor de cibersegurança capaz de compreender o contexto, identificar vulnerabilidades, avaliar riscos e orientar medidas de correção.

> **Importante:** Nenhum modelo foi treinado ou modificado. A especialização foi realizada exclusivamente por meio de arquivos de instruções, conhecimento e configuração do agente.

## 1. Objetivos do Projeto

- Desenvolver uma especialização do DIO Agent voltada à análise de vulnerabilidades.
- Aplicar conceitos de segurança de aplicações (AppSec).
- Identificar e compreender vulnerabilidades como SQL Injection.
- Avaliar riscos considerando impacto, probabilidade e severidade.
- Orientar correções e validações de segurança.
- Incentivar uma abordagem contextualizada, na qual o agente busca compreender o ambiente antes de recomendar procedimentos.

## 2. Tecnologias e Ferramentas

| Tecnologia / Ferramenta | Utilização |
|---|---|
| DIO Agent | Projeto-base utilizado para a especialização. |
| Hermes Agent | Harness utilizado para executar e interagir com o agente. |
| Python | Desenvolvimento do cenário de teste de SQL Injection. |
| Markdown | Criação das skills, arquivos de conhecimento e documentação. |
| Git | Controle de versão. |
| GitHub | Hospedagem e publicação do projeto. |
| Kali Linux | Ambiente utilizado para desenvolvimento e testes. |
| VirtualBox | Virtualização do ambiente de laboratório. |

## 3. Especialização Desenvolvida

A especialização foi construída para orientar o agente a atuar como um mentor de cibersegurança, priorizando a compreensão do contexto e a avaliação dos riscos antes de recomendar ações.

O fluxo de análise proposto contempla:

1. **Compreensão do contexto:** identificação do ativo, finalidade do sistema, exposição e autorização para os testes.
2. **Identificação da vulnerabilidade:** análise da falha e de possíveis ameaças associadas.
3. **Avaliação de risco:** análise de impacto, probabilidade e severidade.
4. **Orientação de correção:** apresentação de medidas para mitigar ou eliminar a vulnerabilidade.
5. **Validação:** orientação sobre como verificar se a correção foi efetiva.

A especialização também considera a tríade CID (Confidencialidade, Integridade e Disponibilidade) para compreender os possíveis impactos de uma vulnerabilidade.

## 4. Arquivos Criados e Modificados

A evolução do agente foi realizada por meio dos seguintes arquivos:

| Arquivo | Alteração | Descrição |
|---|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Define o roteiro e as instruções que orientam a análise de vulnerabilidades. |
| `skills/vulnerability-analysis/README.md` | Criado | Explica a finalidade, o funcionamento e a utilização da nova skill. |
| `agent/knowledge/security-basics.md` | Criado | Reúne conceitos fundamentais de segurança, como vulnerabilidade, ameaça, risco, tríade CID e boas práticas. |
| `agent/persona.md` | Modificado | Acrescenta orientações para o comportamento do agente como mentor de cibersegurança. |
| `AGENTS.md` | Modificado | Registra a nova skill na tabela de habilidades disponíveis e orienta o agente sobre quando utilizá-la. |

Também foram atualizados os arquivos de documentação e organização do repositório, quando necessário, para incluir a nova especialização.

## 5. Testes Realizados

Os testes foram conduzidos em ambiente de laboratório, utilizando cenários controlados para avaliar a capacidade do agente de identificar vulnerabilidades, orientar correções e compreender o contexto de segurança.

### 5.1. Identificação de SQL Injection

Foi desenvolvido um cenário de teste em Python (`app.py`) contendo um formulário de login com uma consulta SQL construída por concatenação direta dos dados fornecidos pelo usuário.

O agente foi solicitado a atuar como especialista em AppSec para:

- Analisar o código apresentado.
- Identificar a vulnerabilidade de SQL Injection.
- Explicar seu funcionamento e os riscos associados.
- Relacionar a técnica à classificação correspondente no MITRE ATT&CK.
- Apresentar uma implementação corrigida.

### 5.2. Correção e Validação

Após a identificação da vulnerabilidade, o código foi modificado para utilizar consultas SQL parametrizadas, evitando a concatenação direta de entradas fornecidas pelo usuário.

Uma nova análise foi solicitada ao agente para verificar a implementação corrigida e avaliar se a vulnerabilidade havia sido mitigada.

### 5.3. Análise Contextual de Infraestrutura

Foi apresentado ao agente um cenário envolvendo um servidor Ubuntu de laboratório exposto à internet.

O objetivo foi verificar se o agente buscava compreender o ambiente antes de recomendar procedimentos, solicitando informações relevantes sobre o servidor, os serviços disponíveis e o contexto da análise.

Esse teste permite avaliar um dos principais comportamentos esperados da especialização: não recomendar comandos ou ações sem antes compreender a situação apresentada.

## 6. Melhoria Implementada

A melhoria escolhida foi a **padronização do processo de análise de vulnerabilidades**, permitindo que diferentes cenários sejam avaliados utilizando critérios consistentes.

A análise considera:

- **Vulnerabilidade:** identificação da falha.
- **Impacto:** possíveis consequências para o sistema e seus dados.
- **Probabilidade:** possibilidade de exploração no contexto apresentado.
- **Severidade:** classificação do risco considerando impacto e probabilidade.
- **Mitigação:** recomendações para correção.
- **Validação:** orientações para verificar a efetividade das medidas adotadas.

Essa melhoria busca tornar as respostas mais organizadas, comparáveis e úteis para a priorização de riscos de segurança.

## 7. Execução

Com o agente iniciado, é possível solicitar análises de código, apresentar cenários de infraestrutura e avaliar o comportamento da especialização desenvolvida.

### Exemplo de solicitação

```text
Atue como especialista em AppSec e analise o código
do meu aplicativo Python.

Identifique possíveis vulnerabilidades, explique os
riscos, avalie impacto, probabilidade e severidade
e apresente recomendações de correção.

Antes de sugerir qualquer procedimento, solicite
as informações necessárias sobre o contexto.
```

## 8. Evidências dos Testes

As evidências contemplam:

- Análise do código vulnerável.
- Identificação e explicação do SQL Injection.
- Código atualizado com consulta parametrizada.
- Nova análise após a correção.
- Interação contextual envolvendo o servidor Ubuntu.

## 9. Considerações Finais

O desenvolvimento deste projeto permitiu explorar como a especialização de agentes de IA pode ser realizada por meio de instruções estruturadas, arquivos de conhecimento e definição de comportamento, sem a necessidade de treinar um novo modelo.

A experiência também proporcionou a aplicação prática de conceitos de segurança de aplicações, identificação de vulnerabilidades, avaliação de riscos e mitigação de falhas.

Mais do que identificar problemas, a proposta foi desenvolver um agente capaz de orientar uma análise de segurança de maneira contextualizada, estruturada e preventiva.

---

**Projeto desenvolvido para fins educacionais como parte do bootcamp Santander - Cibersegurança do Zero à Prática (DIO).**
