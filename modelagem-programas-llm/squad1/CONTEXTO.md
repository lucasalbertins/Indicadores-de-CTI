# Squad 1: programas, documentos e registro

**Leia antes o [`METODO.md`](../METODO.md)**: o método, as decisões, as regras de pendência, o painel e o build são comuns a todos os squads e ficam lá. Aqui fica só o que é do Squad 1.
Criado em 15/12/2026. Desde 21/12/2026 a pasta fica em `modelagem-programas-llm/squad1/`, na branch `padronizacao-squads`.

## Pasta

```
modelagem-programas-llm/squad1/
├── CONTEXTO.md                 este arquivo
├── _specs/                     SolanoTrindade, PernambucanasInovadoras, PPSUS, IPECTI,
│                               CientistaArretado, LabMultiusuarios, APQUniversal (.json)
└── <SIGLA>/mudancas/           relatório "padronização do plano, como estava e como ficou" (.json + .pdf)
                                dos seis programas de 23/12

modelagem-programas-llm/documentos/squad1/   (fora do git)
├── PR26. Solano Trindade/              canvas e plano (v2) consolidados, 18/11/2026, validados com a FACEPE
├── Pernambucana Inovadoras/            canvas [padronizado] [FE atualizados], plano versão final [padronizado]
├── PR14. PPSUS/                        canvas [padronizado] (original e [FE atualizados]), plano [padronizado] da oficina
├── PR18. IPECTI/                       canvas [padronizado] (original e [FE atualizados]), plano [padronizado] da oficina
├── Cientista Arretado/                 canvas VERSÃO FINAL [FE atualizados], plano VERSÃO FINAL 23.02.2026
├── PR2. Laboratórios Multiusuários/    canvas (V5) [FE atualizados], plano (V5), homologados e padronizados
└── PR22. Universal/                    canvas (v2) (original e [FE atualizados]), plano (v1)
```

O usuário nomeia as pastas de documentos como `PRnn. Nome` (não pela sigla, como no Squad 3), mas nem todas seguem o padrão. Não renomear. Cada pasta tem também o PNG "fatores externos, como estava e como ficou" da revisão de FE.

Os canvas `[FE atualizados]` são os que a equipe de modelagem devolveu com os fatores externos já nos códigos da tabela final (27/11/2026), com comentários de revisão; são eles que entram no `.oml`. Os planos do PPSUS, do IPECTI e do APQ Universal não vieram em versão mais nova e foram copiados da pasta da oficina.

## Programas

| Pasta dos documentos | Programa | PR | Sigla da spec / pasta no src | Fase | Documentos usados |
|---|---|---|---|---|---|
| `PR26. Solano Trindade` | Programa de Apoio a Estudos Étnico-raciais Solano Trindade | PR26 | `SolanoTrindade` (`programasApoioAPesquisa/SolanoTrindade/`), novo em 15/12 | **1. Gerado, com pendências** (`7c6ceff`). Pendências P58–P72 (a G3 foi resolvida em 21/12, e a G5 em 22/12) | canvas e plano (v2) consolidados |
| `Pernambucana Inovadoras` | Pernambucanas Inovadoras | PR10 | `PernambucanasInovadoras` (`programasApoioAPesquisa/PernambucanasInovadoras/`), refeito em 23/12 | **1. Gerado, com pendências** (`3baa8c4`). P139–P143 | canvas [padronizado] [FE atualizados]; plano versão final [padronizado] |
| `PR14. PPSUS` | PPSUS | PR14 | `PPSUS` (`programasApoioAPesquisa/PPSUS/`), refeito em 23/12; a pasta `metricasPPSUS/` ficou como estava | **1. Gerado, com pendências** (`3baa8c4`). P144–P154 e P194 | canvas [padronizado] [FE atualizados]; plano [padronizado] da oficina |
| `PR18. IPECTI` | IPECTI | PR18 | `IPECTI` (`programasApoioAPesquisa/IPECTI/`), novo em 23/12 | **1. Gerado, com pendências** (`3baa8c4`). P155–P165 e P195 | canvas [padronizado] [FE atualizados]; plano [padronizado] da oficina |
| `Cientista Arretado` | Cientista Arretado | PR6 | `CientistaArretado` (`programasApoioAPesquisa/CientistaArretado/`), refeito em 23/12 | **1. Gerado, com pendências** (`3baa8c4`). P166–P176 | canvas VERSÃO FINAL [FE atualizados]; plano VERSÃO FINAL 23.02.2026 |
| `PR2. Laboratórios Multiusuários` | Laboratórios Multiusuários e Acervos | PR2 | `LabMultiusuarios` (`programasApoioAPesquisa/LabMultiusuarios/`), refeito em 23/12 | **1. Gerado, com pendências** (`3baa8c4`). P177–P184 | canvas (V5) [FE atualizados]; plano (V5) |
| `PR22. Universal` | APQ Universal | PR22 | `APQUniversal` (`programasApoioAPesquisa/APQUniversal/`), novo em 23/12 | **1. Gerado, com pendências** (`3baa8c4`). P185–P193 | canvas (v2) [FE atualizados]; plano (v1), ainda rascunho |

Fase: a do ciclo de cada programa (seção 9 do `METODO.md`); entre parênteses, o commit da geração (fase 1) ou da finalização (fase 4). No painel, as fases 1 a 3 aparecem como `pendente`.

Os sete programas do Squad 1 já entraram. Se chegar outro:

1. Conferir se o programa já existe em `src/.../programas/`. Programa que já existe é **refeito** a partir dos documentos novos.
2. Acrescentar a sigla na `ordem` do Squad 1 em `modelagem-programas-llm/geral.json`.
3. Numerar as pendências a partir da próxima livre (ver o `METODO.md`; em 23/12 era a **P196**).

## O que caracteriza os documentos do Squad 1

O Solano Trindade veio **sem a revisão de padronização** que os documentos do Squad 3 tiveram (nada de `[revisão Claude]`): sem alterações controladas e sem comentários, mas com códigos de fatores externos da numeração anterior à tabela final de 27/11 (FE.OP8/OP16/AM12/AM14 = FE.OP10/OP5/AM13/AM15), códigos que não existem no catálogo de 07/07 (PC3.14, PC3.15, PU1.20, PU1.21, FI2.14, EN5.7 com outro sentido), vários rótulos de fonte trocados no plano e nomes de métrica fora do padrão da ontologia. Esperar o mesmo nos próximos: conferir cada código pelo texto.

Os seis programas de 23/12 confirmaram o padrão, com variações por programa:

1. **Códigos locais.** O Cientista Arretado é anterior ao catálogo e numera parceiros, entradas e públicos localmente (PC1 a PC5, EN1 a EN7, PU.DI1 a PU.DI5); tudo foi ligado pelo texto (P166). Nos outros, há códigos trocados ou inexistentes (PU3.7/PU3.8 no Pernambucanas, PU4.1/PU4.4 no PPSUS, PC4.11/PC4.12/PU1.19 no APQ Universal).
2. **Atividades e saídas.** Todos numeram AC e SA localmente; o `.oml` liga pelo sentido às AC1–AC39 e SA1–SA49. O que não tem equivalente ficou fora, com pendência da modelagem.
3. **Planos.** Fontes rotuladas por pergunta (`PAn.FIx.y`) ou com o código de outra métrica, fontes com numeração local (FI1, FI2) em vez do catálogo, códigos de métrica repetidos, métricas sem fonte e métricas sem nome curto. No APQ Universal, células mescladas com "/" e itens em vermelho, que neste squad marcam rascunho, não exclusão.
4. **Ferramenta.** O `plano2spec.py` não leu estes planos (4 ou 5 colunas, rótulos variados). As specs foram montadas por um leitor tolerante, fora do repositório, e cada correção de rótulo virou pendência.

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

| 23/12/2026 | Seis programas gerados na **fase 1**: Pernambucanas Inovadoras (PR10), PPSUS (PR14), Cientista Arretado (PR6) e Lab. Multiusuários (PR2) refeitos; IPECTI (PR18) e APQ Universal (PR22) novos, com `includes` no bundle. Pendências P139–P193 (55, 15 impedem). owlReason 48/0. Painel republicado (versão `1798034673-c262`). Documentos copiados para a pasta externa. Commit `3baa8c4`, com push. |
| 23/12/2026 | Planos dos seis programas padronizados pelo catálogo como **sugestão** para a reunião com o squad, em alterações controladas (autor Claude), ao lado dos originais em `documentos/squad1/` e na pasta externa: títulos das métricas em itálico, fontes uma por linha com o código da métrica e a descrição do catálogo, métodos do Quadro 9, custo pelo Quadro 10, riscos e limitações no padrão. Rejeitar tudo devolve o original (texto e quebras de linha). Relatórios em `squad1/<SIGLA>/mudancas/`. Custos recalculados viraram as pendências P194 (PPSUS) e P195 (IPECTI). O `.oml` não muda até o squad aceitar, com uma exceção: a PA18.ME4 do Lab. Multiusuários, escrita PA18.M4, tinha ficado fora e entrou (owlReason 48/0). |

Próximo: reunião com o squad (23/12, 17h); fase 2 (conferir) dos sete programas.
