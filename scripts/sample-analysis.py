"""Análise simples usando dados sintéticos.

Este script não consome dados reais. Ele existe apenas para demonstrar
como os registros de risco poderiam ser carregados e sumarizados.
"""

import pandas as pd

risks = [
    {
        "risk_id": "AI-R001",
        "domain": "Shadow AI",
        "impact": "Alto",
        "likelihood": "Alta",
        "inherent_risk": "Crítico",
        "status": "Aberto"
    },
    {
        "risk_id": "AI-R002",
        "domain": "Model Risk",
        "impact": "Alto",
        "likelihood": "Média",
        "inherent_risk": "Alto",
        "status": "Planejado"
    },
    {
        "risk_id": "AI-R003",
        "domain": "Privacidade",
        "impact": "Alto",
        "likelihood": "Média",
        "inherent_risk": "Alto",
        "status": "Em tratamento"
    },
    {
        "risk_id": "AI-R004",
        "domain": "Terceiros",
        "impact": "Médio",
        "likelihood": "Média",
        "inherent_risk": "Médio",
        "status": "Aberto"
    },
    {
        "risk_id": "AI-R005",
        "domain": "Segurança",
        "impact": "Alto",
        "likelihood": "Média",
        "inherent_risk": "Alto",
        "status": "Planejado"
    }
]

df = pd.DataFrame(risks)

summary = (
    df.groupby(["inherent_risk", "status"])
      .size()
      .reset_index(name="count")
      .sort_values(["inherent_risk", "status"])
)

print("Resumo sintético de riscos - ai-governance-security-framework")
print(summary.to_string(index=False))
