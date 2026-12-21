# Squad 3: programas, documentos e registro

**Leia antes o [`METODO.md`](../METODO.md)**: o método, as decisões, as regras de pendência, o painel e o build são comuns a todos os squads e ficam lá. Aqui fica só o que é do Squad 3.
Criado em 15/12/2026; método comum separado no mesmo dia, quando o Squad 1 entrou. Desde 21/12/2026 a pasta fica em `modelagem-programas-llm/squad3/`, na branch `padronizacao-squads`.

## Pasta

```
modelagem-programas-llm/squad3/
├── CONTEXTO.md     este arquivo
├── _specs/         AMD.json, BFP.json, BIA.json, BPP.json, PIBIC.json, TECNOVA.json
└── <SIGLA>/mudancas/   relatórios "como estava e como ficou" (AMD, BFP, BIA, BPP, PIBIC, TECNOVA)

modelagem-programas-llm/documentos/squad3/   (fora do git)
└── AMD/  BFP/  BIA/  BPP/  PIBIC/  TECNOVA/    documentos de cada programa (2 por programa, todos [revisão Claude])
```

## Programas

| Pasta | Programa | PR | Situação no repositório |
|---|---|---|---|
| AMD | Auxílio à Mobilidade Discente | PR20 | **criado em 15/12** (`programasFormacaoFixacaoTalentos/AMD/`) |
| BFP | Bolsa de Fixação de Pesquisadores | PR4 | **refeito em 15/12** (`BFP.oml`, `PA_BFP.oml`) |
| BIA | Programa de Bolsas de Incentivo Acadêmico | **PR16** (era PR50) | **refeito em 15/12** como PR16, como dizem os documentos (pendência P25: equipe confirmar). O `PA_BIA.oml` antigo tinha 10 métricas que o plano novo não tem (P35; versão anterior no commit 8433a80) |
| BPP | Bolsa Pernambucana de Produtividade | PR8 | **refeito em 15/12** (`BPP.oml`, `PA_BPP.oml`); `metricasBPP/` mantido (bate com o plano novo) |
| PIBIC | Programa de Bolsas de Iniciação Científica | PR12 | **refeito em 15/12** (`PIBIC.oml`, `PA_PIBIC.oml`) |
| TECNOVA | Tecnova | PR28 | **criado em 15/12** (`programasEmpreendedorismoInovacao/Tecnova/`) |

Categorias: AMD, BFP, BIA, BPP e PIBIC em `programasFormacaoFixacaoTalentos`; Tecnova em `programasEmpreendedorismoInovacao` (pasta e alias `Tecnova`). O PR14 (PPSUS, fora do Squad 3) tem nome e descrição herdados do PBPG (vestígio, não corrigido).

Pendências do Squad 3: P1–P57 (AMD P1–P16; BFP, BIA, BPP, PIBIC e Tecnova P17–P57) + G1–G4. Em 15/12: 61 abertas, 19 impedem, 42 ressalvas.

## Documentos antigos

- Em 15/12/2026, com autorização do usuário, foram **apagados 44 documentos antigos** do Squad 3: 32 em `modelagem-programas-llm/context/` (canvas, planos, análises de padronização e revisões `[revisão Claude]` de AMD, BFP, BIA, BPP, PIBIC e Tecnova) e 12 em `novosFE/Squad 3/<programa>/` (canvas `[FE atualizados]` e PNGs).
- Continuam no repositório e **não devem ser usados como fonte desses programas**: `experimento-2026-08/context/canvas-BPP.pdf`/`.txt` e `Canvas da Estratégia BIA v.2 [consolidado.docx].pdf` (versões antigas, rastreadas no git) e `experimento-2026-08/export/BIA-claude-opus-5-22-09-2026/` (export de setembro). A `analise-canvas-planos-AMD-PIBIC-BFP-BPP.md` (análise de outubro sobre as versões antigas; serve só como histórico de decisões) ficou fora do repositório.

## Registro

| Data | O que |
|---|---|
| 15/12/2026 | Pasta `squad3/` criada; 44 documentos antigos apagados; pendências gerais G1–G4 confirmadas; painel publicado. Aguardando os documentos do usuário. |
| 15/12/2026 | Documentos recebidos (2 por programa, todos `[revisão Claude]`). Gerador e specs criados. **AMD criado** (PR20): `AMD.oml` + `PA_AMD.oml`, no bundle, owlReason 48 testes / 0 falhas. Pendências P1–P16 (AMD) + G3 marcada para o AMD. Painel reestruturado com abas. |
| 15/12/2026 | **BFP, BIA, BPP, PIBIC e Tecnova** gerados, no bundle, owlReason 48/0 após cada um. Pendências P17–P57 (61 no total com G1–G4; 19 impedem). Painel publicado (versão `1797366470-6acd`). Nada commitado. |
| 15/12/2026 | Squad 1 entrou. Gerador, painel e `geral.json` movidos para `squads/` (eram `squad3/_gerador`, `squad3/_painel`, `squad3/_specs/geral.json`); método comum movido para `squads/CONTEXTO.md`. Os 12 `.oml` regerados saíram idênticos byte a byte. Painel separado por squad (versão `1797374216-36dc`). |

Próximo: o time corrigir os documentos; quando voltarem, reextrair, ajustar a spec, regerar e marcar as pendências como resolvidas. Detalhamento OpenMath das fórmulas (`metricas<SIGLA>/`) ainda não decidido.
