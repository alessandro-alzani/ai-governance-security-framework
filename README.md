# AI Governance & Security Framework

## Governança de IA, risco de modelos e proteção de dados

**Referências de trabalho:** Shadow AI · Model Risk · Data Security · AI Controls · Fraud Detection

> **Confidencialidade**  
> Este repositório usa dados fictícios, exemplos sintéticos e estruturas anonimizadas. Ele não contém evidências internas, nomes de clientes, diagramas produtivos, vulnerabilidades exploráveis, credenciais ou informações confidenciais.

---

## Por que este projeto existe

A IA entrou nas empresas antes da governança amadurecer. O resultado é uso não inventariado, prompts com dados sensíveis, fornecedores difíceis de avaliar, decisões automatizadas sem rastreabilidade e modelos que podem degradar com o tempo. Este framework organiza a conversa entre segurança, dados, jurídico, compliance e áreas de negócio.

---

## Cenário simulado

Empresa com adoção acelerada de IA generativa e modelos analíticos, uso por áreas de negócio, fornecedores externos, dados sensíveis e necessidade de avaliar riscos sem bloquear inovação.

---

## Perguntas que o modelo responde

- Quais casos de uso de IA existem e quais dados utilizam?
- Como tratar Shadow AI sem transformar segurança em departamento do “não”?
- Que controles mínimos devem existir antes de colocar IA em produção?
- Como medir risco, acurácia, drift, privacidade e impacto operacional?


---

## Decisões de desenho

- Separar IA generativa, modelos preditivos e automações para não aplicar o mesmo controle em tudo.
- Tratar prompt, dataset, modelo, saída e decisão como componentes auditáveis.
- Criar critérios de risco antes da aprovação do caso de uso.
- Ligar governança de IA a proteção de dados, segurança e gestão de terceiros.


---

## O que este repositório contém

- Inventário de casos de uso de IA
- Matriz de risco de IA
- Checklist de segurança para prompts e modelos
- Template de model card e data card
- Avaliação de fornecedores de IA
- Indicadores de risco, performance e drift


---

## Indicadores sugeridos

- Casos de uso de IA inventariados
- Casos de alto risco sem aprovação
- Prompts com dados sensíveis bloqueados
- Modelos com monitoramento de drift
- Fornecedores de IA avaliados


---

## Estrutura do repositório

```text
ai-governance-security-framework/
├── README.md
├── docs/
│   ├── 01-executive-summary.md
│   ├── 02-premissas-e-decisoes.md
│   └── 03-roadmap.md
├── templates/
│   ├── risk-register-template.csv
│   ├── control-matrix-template.csv
│   └── kpi-kri-catalog.md
├── diagrams/
│   └── reference-architecture.md
├── scripts/
│   └── sample-analysis.py
└── references/
    └── frameworks-and-standards.md
```

| Área | Finalidade |
|---|---|
| `docs/01-executive-summary.md` | leitura executiva do risco de IA |
| `docs/02-premissas-e-decisoes.md` | decisões de governança e escopo |
| `templates/` | riscos, controles e indicadores para IA |
| `diagrams/reference-architecture.md` | fluxo de aprovação e monitoramento |
| `scripts/sample-analysis.py` | análise sintética de risco de modelo |


---

## Como eu usaria este modelo em uma organização

1. Definir o escopo do problema e o risco de negócio associado.
2. Inventariar ativos, processos, dados, responsáveis e dependências.
3. Classificar riscos por impacto, probabilidade, exposição e criticidade.
4. Mapear controles existentes, lacunas, evidências e donos.
5. Definir indicadores executivos e operacionais.
6. Criar um roadmap com prioridades, prazos e responsáveis.
7. Revisar resultados periodicamente em comitê ou fórum de governança.

---

## Limites do material

Este repositório é uma referência pública. Ele não substitui assessment formal, desenho de arquitetura específico, análise jurídica, pentest, auditoria independente ou validação em ambiente produtivo. O uso correto depende de contexto, apetite a risco, arquitetura, regulação aplicável e maturidade da organização.

---

## Evolução planejada

- Adicionar model card completo com exemplo fictício.
- Incluir matriz de classificação de risco por caso de uso.
- Criar dataset sintético para demonstrar drift e performance.
