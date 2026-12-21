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

| Pasta | Programa | PR | Fase | Documentos usados | No repositório |
|---|---|---|---|---|---|
| AMD | Auxílio à Mobilidade Discente | PR20 | **2. Conferido, aguardando o squad** (`c084a82`) | canvas v.2, plano v3 | novo em 15/12 (`programasFormacaoFixacaoTalentos/AMD/`) |
| BFP | Bolsa de Fixação de Pesquisadores | PR4 | **2. Conferido, aguardando o squad** (`b20b75f`) | canvas v.3, plano v.3 | refeito em 15/12 (`BFP.oml`, `PA_BFP.oml`) |
| BIA | Programa de Bolsas de Incentivo Acadêmico | **PR16** (era PR50) | **2. Conferido, aguardando o squad** (`be5b33b`) | canvas v.2, plano v2 | refeito em 15/12 como PR16, como dizem os documentos (P25, resolvida em 21/12). O `PA_BIA.oml` antigo tinha 10 métricas que o plano novo não tem (P35; versão anterior no commit 8433a80) |
| BPP | Bolsa Pernambucana de Produtividade | PR8 | **2. Conferido, aguardando o squad** (`b9359a3`) | canvas v4, plano v3 | refeito em 15/12 (`BPP.oml`, `PA_BPP.oml`); `metricasBPP/` mantido (bate com o plano novo, mas a fórmula da PA1.ME4 é circular: P74) |
| PIBIC | Programa de Bolsas de Iniciação Científica | PR12 | **2. Conferido, aguardando o squad** (`7b769f6`) | canvas v2, plano v2 | refeito em 15/12 (`PIBIC.oml`, `PA_PIBIC.oml`); AC39 e SA49 criadas em 21/12 para o compartilhamento com Lattes e Sucupira (P42) |
| TECNOVA | Tecnova | PR28 | **1. Gerado, com pendências** (`76294e5`) | canvas v.03, plano v2 | novo em 15/12 (`programasEmpreendedorismoInovacao/Tecnova/`) |

Fase: a do ciclo de cada programa (seção 9 do `METODO.md`); entre parênteses, o commit da geração (fase 1) ou da finalização (fase 4). No painel, as fases 1 a 3 aparecem como `pendente`. Documentos usados: as versões `[revisão Claude]` que estão em `documentos/squad3/<pasta>/`.

Categorias: AMD, BFP, BIA, BPP e PIBIC em `programasFormacaoFixacaoTalentos`; Tecnova em `programasEmpreendedorismoInovacao` (pasta e alias `Tecnova`). O PR14 (PPSUS, fora do Squad 3) tem nome e descrição herdados do PBPG (vestígio, não corrigido).

Pendências do Squad 3: P1–P57 (AMD P1–P16; BFP, BIA, BPP, PIBIC e Tecnova P17–P57) e as das conferências, P73 (BFP) e P74 (BPP) + G1–G4. Em 15/12: 61 abertas, 19 impedem, 42 ressalvas. Em 21/12, com a G5 (comum a todos os squads) e a P6 resolvida: 61 abertas (18 impedem, 43 ressalvas), 47 para o squad e 14 com a equipe de modelagem. Depois da conferência do BFP (P73): 62 abertas (18 impedem, 44 ressalvas), 48 para o squad e 14 com a equipe de modelagem. Depois da do BIA (P25 resolvida): 61 abertas (18 impedem, 43 ressalvas), 48 para o squad e 13 com a equipe de modelagem. Depois da do BPP (P74): 62 abertas (18 impedem, 44 ressalvas), 48 para o squad e 14 com a equipe de modelagem. Depois da do PIBIC (P42 resolvida): 61 abertas (17 impedem, 44 ressalvas), 48 para o squad e 13 com a equipe de modelagem.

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
| 21/12/2026 | Migração para a branch `padronizacao-squads`: specs, relatórios de fatores externos e este arquivo em `modelagem-programas-llm/squad3/`; documentos em `documentos/squad3/` (fora do git). Os 6 programas entram na **fase 1** (gerado, com pendências), um commit cada: `c084a82` AMD, `b20b75f` BFP, `be5b33b` BIA, `b9359a3` BPP, `7b769f6` PIBIC, `76294e5` Tecnova. No bundle, owlReason 48/0. Branch publicada no GitHub. |
| 21/12/2026 | Pendências divididas entre squad e equipe de modelagem (`METODO.md`, seção 6). **AMD conferido (fase 2):** documentos extraídos de novo e códigos conferidos pelo texto, sem divergência nova. SA48 criada em `saidas.oml` e ligada à SA3 (P6 resolvida). P1 cita o "Gerall" do PU.IN4.9; P9 e P13 indicam modelos de métrica do PBPG. owlReason 48/0. Painel republicado (versão `1797858370-5605`), com o link `#squad3/AMD` para o representante: 13 pendências para o squad (5 impedem) e 3 com a modelagem (G3, P5, P16). |
| 21/12/2026 | **BFP conferido (fase 2):** documentos extraídos de novo; plano comparado com a spec por script (11 perguntas e 33 métricas iguais, salvo a notação das fórmulas); códigos conferidos pelo texto, sem divergência nova. As 33 métricas têm os mesmos nomes do BFP antigo da `main`; os públicos e parceiros que saíram não estão no canvas novo. Nova **P73** (PA9 cita a natureza jurídica do empregador, que nenhuma métrica desagrega); a P20 passou a indicar o modelo do PBPG (Taxa PPG Excelência e Taxa PPG Emergentes). Só mudou um comentário no `PA_BFP.oml` (owlReason 48/0). Painel republicado (versão `1797859134-e680`), com o link `#squad3/BFP` para o representante: 9 ressalvas para o squad, nenhuma impede; os 3 bloqueios são G1, G2 e G3, da modelagem. |
| 21/12/2026 | **BIA conferido (fase 2):** documentos extraídos de novo; plano e códigos conferidos, sem divergência nova; PR16 livre na ontologia (o PR50 só aparece no experimento de agosto). P25 resolvida (fica o PR16: o catálogo não numera os programas, e BFP, BPP e PIBIC usam nos documentos o número da ontologia). P29 corrigida (no PIBIC, "af" é ação afirmativa); P30 indica o modelo do PIBIC (Taxa Evasão Cursos Graduação e Diferencial Evasão Bolsistas PIBIC); P35 lista as métricas e os escopos a recuperar, em vez de apontar um commit. Nenhum `.oml` mudou. Painel republicado (versão `1797859553-773d`), com o link `#squad3/BIA` para o representante: 9 pendências para o squad (5 impedem) e 1 com a modelagem (P28). |
| 21/12/2026 | **BPP conferido (fase 2):** documentos extraídos de novo; plano comparado com a spec por script (13 perguntas e 45 métricas idênticas); códigos conferidos pelo texto, sem divergência nova. As 45 métricas têm os mesmos nomes do BPP antigo da `main`, que ligava códigos literais a itens de outro sentido (AC5, SA5, PC1.10 e os 5 FE); o novo liga pelo sentido. Nova **P74** (modelagem): em `metricasBPP/PA1.ME4.oml` o numerador da divisão aponta para a própria taxa (fórmula circular, erro de julho de 2026; único caso nos 31 arquivos de detalhamento), a corrigir quando o squad criar a métrica de publicações Scopus por quartil (P37). P38 corrigida (as fórmulas têm uma frase com o resultado e os índices; falta definir as variáveis; a PA9.ME3 não tem desencontro). Nenhum `.oml` mudou. Painel republicado (versão `1797860067-ac8f`), com o link `#squad3/BPP` para o representante: 5 ressalvas para o squad, nenhuma impede; os bloqueios são G1 e G3, da modelagem. |
| 21/12/2026 | **PIBIC conferido (fase 2):** documentos extraídos de novo; plano comparado com a spec por script (7 perguntas e 36 métricas idênticas); códigos conferidos pelo texto, sem divergência nova. No plano, as 663 inserções e 307 exclusões controladas são todas da revisão de padronização. A revisão tem dois erros, registrados na P43: esvaziou 9 fórmulas originais sem marcar a exclusão (rejeitar a nova não traz a antiga de volta) e esqueceu a FI3.2 na PA7.ME4. A P44 registra os dois estilos de nome no mesmo plano. AC39 e SA49 criadas em `atividadesChave.oml` e `saidas.oml` (`64f1e16`) e ligadas à AC5 e à SA5 (P42 resolvida); o PIBIC antigo da `main` ligava a AC5 e a SA5 pelo código, a itens de outro sentido. owlReason 48/0. Painel republicado (versão `1797864906-0e98`), com o link `#squad3/PIBIC` para o representante: 3 ressalvas para o squad, nenhuma impede; os 4 bloqueios são G1 a G4, da modelagem. |

Próximo: fase 2 do Tecnova. O AMD, o BFP, o BIA, o BPP e o PIBIC aguardam os documentos corrigidos pelo squad (fase 3); depois vem a finalização (fase 4: reextrair, ajustar a spec, regerar e marcar as pendências como resolvidas). As P5 e P16 do AMD (aproximações e nomes de métrica) serão decididas junto com as equivalentes dos outros programas (no BIA, os nomes "Número de Bolsistas Migrados para PIBIC/FACEPE" e "Número Total de Concluintes da Bolsa BIA", fora do padrão Quantidade/Taxa; no PIBIC, a P44). A P28 (público "IES públicas" do BIA) entra no lote de catálogo e ontologia, com G1–G5 e P58–P60. Detalhamento OpenMath das fórmulas (`metricas<SIGLA>/`) ainda não decidido.
