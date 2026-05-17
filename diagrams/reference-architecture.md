# Arquitetura de Referência

Diagrama em Mermaid para representar o fluxo lógico deste projeto. Pode ser colado no README ou convertido em imagem posteriormente.

```mermaid
flowchart LR
    A[Contexto de negócio] --> B[Inventário e classificação]
    B --> C[Análise de risco]
    C --> D[Controles e responsáveis]
    D --> E[Evidências e indicadores]
    E --> F[Reporte executivo]
    F --> G[Plano de ação]
    G --> C

    subgraph Governanca_IA
        C
        D
        E
    end
```

## Como evoluir este diagrama

- Separar camadas técnicas, operacionais e executivas.
- Incluir sistemas ou fontes de dados apenas de forma genérica.
- Não publicar nomes reais de aplicações, ambientes, endereços, fornecedores internos ou fluxos sensíveis.
