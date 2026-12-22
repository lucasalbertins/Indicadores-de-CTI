# Squad 1: programas, documentos e registro

**Leia antes o [`METODO.md`](../METODO.md)**: o método, as decisões, as regras de pendência, o painel e o build são comuns a todos os squads e ficam lá. Aqui fica só o que é do Squad 1.
Criado em 15/12/2026. Desde 21/12/2026 a pasta fica em `modelagem-programas-llm/squad1/`, na branch `padronizacao-squads`.

## Pasta

```
modelagem-programas-llm/squad1/
├── CONTEXTO.md                 este arquivo
└── _specs/                     SolanoTrindade.json

modelagem-programas-llm/documentos/squad1/   (fora do git)
├── PR26. Solano Trindade/      canvas e plano (v2) consolidados, 18/11/2026, validados com a FACEPE
└── <outros programas>/         ainda vão chegar
```

O usuário nomeia as pastas de documentos como `PRnn. Nome` (não pela sigla, como no Squad 3). Não renomear.

## Programas

| Pasta dos documentos | Programa | PR | Sigla da spec / pasta no src | Fase | Documentos usados |
|---|---|---|---|---|---|
| `PR26. Solano Trindade` | Programa de Apoio a Estudos Étnico-raciais Solano Trindade | PR26 | `SolanoTrindade` (`programasApoioAPesquisa/SolanoTrindade/`), novo em 15/12 | **1. Gerado, com pendências** (`7c6ceff`). Pendências P58–P72 (a G3 foi resolvida em 21/12, e a G5 em 22/12) | canvas e plano (v2) consolidados |

Fase: a do ciclo de cada programa (seção 9 do `METODO.md`); entre parênteses, o commit da geração (fase 1) ou da finalização (fase 4). No painel, as fases 1 a 3 aparecem como `pendente`.

Os demais programas do Squad 1 ainda não chegaram. Ao começar cada um:

1. Conferir se o programa já existe em `src/.../programas/` (hoje: CientistaArretado, LabMultiusuarios, PernambucanasInovadoras, PPSUS, SolanoTrindade, DesafiosGov, RedesInovacao, Tecnova, PBPG, AMD, BFP, BIA, BPP, PIBIC, eCRIA, PortoDigital, PROUPE, REPEPE). Programa que já existe é **refeito** a partir dos documentos novos.
2. Acrescentar a sigla na `ordem` do Squad 1 em `modelagem-programas-llm/geral.json`.
3. Numerar as pendências a partir da próxima livre (ver o `METODO.md`; em 21/12 era a **P87**).

## O que caracteriza os documentos do Squad 1

O Solano Trindade veio **sem a revisão de padronização** que os documentos do Squad 3 tiveram (nada de `[revisão Claude]`): sem alterações controladas e sem comentários, mas com códigos de fatores externos da numeração anterior à tabela final de 27/11 (FE.OP8/OP16/AM12/AM14 = FE.OP10/OP5/AM13/AM15), códigos que não existem no catálogo de 07/07 (PC3.14, PC3.15, PU1.20, PU1.21, FI2.14, EN5.7 com outro sentido), vários rótulos de fonte trocados no plano e nomes de métrica fora do padrão da ontologia. Esperar o mesmo nos próximos: conferir cada código pelo texto.

O catálogo de códigos é mantido pela nossa equipe (`METODO.md`, seção 6). PC3.14/PC3.15, PU1.20/PU1.21 e a Estratégia Nacional de CT&I (P58–P60) são itens legítimos que faltam no catálogo: quem os inclui, no catálogo e na ontologia, somos nós. O FI2.14 (P66) fica com o squad, que o troca pelo FI2.1 AgilFAP; se for outra fonte, o squad avisa.

## Documentos antigos

- `experimento-2026-08/context/canvas-PBPG.pdf` e `canvas-PBPG.txt` (julho/agosto de 2026) são versões antigas. Se o PBPG for do Squad 1, **não usar**.
- Mesma regra do Squad 3: só valem os documentos de `documentos/squad1/<pasta do programa>/`.

## Registro

| Data | O que |
|---|---|
| 15/12/2026 | Pasta `squad1/` criada. Painel passou a ser separado por squad (Squad 1 aparece como "aguardando documentos"). |
| 15/12/2026 | Primeiro programa recebido: **Solano Trindade** (PR26). `SolanoTrindade.oml` + `PA_SolanoTrindade.oml` criados em `programasApoioAPesquisa/SolanoTrindade/`, no bundle, owlReason 48 testes / 0 falhas. Pendências P58–P72 (5 impedem, 10 ressalvas) + G3 e a nova G5 (EN2.x/EN5.7, catálogo × ontologia). Gerador passou a aceitar várias marcas por métrica e rótulo de exibição no painel. Painel publicado (versão `1797386362-48c2`). Nada commitado. |
| 21/12/2026 | Migração para a branch `padronizacao-squads`: spec e este arquivo em `modelagem-programas-llm/squad1/`; documentos em `documentos/squad1/` (fora do git). Solano Trindade na **fase 1** (gerado, com pendências), commit `7c6ceff`. No bundle, owlReason 48/0. Branch publicada no GitHub. |
| 21/12/2026 | Pendências divididas entre squad e equipe de modelagem (`METODO.md`, seção 6). No Solano Trindade, 9 ficam com o squad e 6 com a modelagem (P58, P59, P60, P62, P63, P71), além das G*. A ação da P58 deixou de pedir um catálogo mais novo, e a da P66 passou a ser trocar o FI2.14 pelo FI2.1. Painel republicado (versão `1797858370-5605`). |
| 21/12/2026 | No lote de catálogo e ontologia do Squad 3, a G3 foi resolvida: o PC3.1 passou a ICT em geral, como no catálogo, e o Solano Trindade passou a ligá-lo (o canvas ficou sem 2 dos 6 parceiros, FORPROEX e ABPN, da P58). A faixa citada na P62 passou a AC1 a AC39. Painel republicado (versão `1797871360-dc74`). |

Próximo: fase 2 (conferir) do Solano Trindade; os demais programas do Squad 1 entram pela fase 1 quando os documentos chegarem.
