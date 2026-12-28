# Squad 2: programas, documentos e registro

**Leia antes o [`METODO.md`](../METODO.md)**: o método, as decisões, as regras de pendência, o painel e o build são comuns a todos os squads e ficam lá. Aqui fica só o que é do Squad 2.
Criado em 28/12/2026, quando chegaram os canvas homologados de 05/12/2026 e os planos mais recentes dos oito programas.

## Pasta

```
modelagem-programas-llm/squad2/
├── CONTEXTO.md         este arquivo
├── _specs/             RedesInovacao, DesafiosGov, COMPETResidenciaTecnologica, COMPETSuperior,
│                       COMPETSolucoes, ProStartupsIncubadoras, ProStartupsOperacao, Centelha (.json)
└── <SIGLA>/mudancas/   relatórios "como estava e como ficou" da padronização do canvas e do plano (JSON e PDF)

modelagem-programas-llm/documentos/squad2/   (fora do git)
└── Redes de Inovação/  Desafios.gov/  COMPET Residência Tecnológica/  COMPET Superior/
    COMPET Soluções/  Pró-Startups Incubadoras/  Pró-Startups Operação/  Centelha/
```

Em `documentos/squad2/<programa>/` ficam, de cada programa, o canvas e o plano como vieram do squad e as versões `[revisão Claude]` (o nome do arquivo já dizia "padronizado") ou `[padronizado][revisão Claude]` (as usadas hoje). Os canvas do COMPET Residência Tecnológica, do COMPET Superior e do COMPET Soluções já seguiam o catálogo e a tabela final de fatores externos e não ganharam versão nova. A pasta do COMPET Superior tem também um canvas "v3 cocriada e padronizada", anterior ao de 05/12, que não foi usado.

## Programas

| Pasta | Programa | PR | Fase | Documentos usados | No repositório |
|---|---|---|---|---|---|
| RedesInovacao | Redes de Inovação | PR3 | **1. Gerado, com pendências** | canvas de 05/12/2026 e plano v4.0, padronizados por nós | canvas e plano refeitos em 28/12 (substituíram os `.oml` antigos) |
| DesafiosGov | Desafios.gov | PR7 | **1. Gerado, com pendências** | canvas de 05/12/2026 e plano v4.0, padronizados por nós | canvas e plano refeitos em 28/12 (substituíram os `.oml` antigos) |
| COMPETResidenciaTecnologica | COMPET Residência Tecnológica | PR11 (também no plano do Espaços CRIA, P197) | **1. Gerado, com pendências** | canvas de 05/12/2026 (sem mudança) e plano v6, padronizado por nós | novo em 28/12 (`programasFormacaoFixacaoTalentos/`) |
| COMPETSuperior | COMPET Superior | PR15 | **1. Gerado, com pendências** | canvas de 05/12/2026 (sem mudança) e plano v3, padronizado por nós | novo em 28/12 (`programasFormacaoFixacaoTalentos/`) |
| COMPETSolucoes | COMPET Soluções | PR19 | **1. Gerado, com pendências** | canvas de 05/12/2026 (sem mudança) e plano v2, padronizado por nós | novo em 28/12 |
| ProStartupsIncubadoras | Pró-Startups Incubadoras | PR23 | **1. Gerado, com pendências** | canvas de 13/12/2026 e plano v1.0, padronizados por nós | novo em 28/12 |
| ProStartupsOperacao | Pró-Startups Operação | PR27 | **1. Gerado, com pendências** | canvas de 05/12/2026 e plano v1.0, padronizados por nós | novo em 28/12 |
| Centelha | Centelha 3 Pernambuco | **PR33** (provisório, P201) | **1. Gerado, com pendências** | canvas e plano v1.0, padronizados por nós | novo em 28/12 |

Fase: a do ciclo de cada programa (seção 9 do `METODO.md`). Os programas sem pasta indicada estão em `programasEmpreendedorismoInovacao`. Os números PR3 a PR27 são os dos canvas homologados; o Centelha trazia "PRx" e ganhou o próximo número livre.

## Decisões de 28/12/2026

1. **Mesmo processo dos squads 1 e 4:** canvas e plano padronizados pelo catálogo (07/07/2026) e pela tabela final de fatores externos (27/11/2026), com alterações controladas (autor Claude) e um relatório "como estava e como ficou"; rejeitar tudo devolve o original, conferido parágrafo a parágrafo (nos planos, também as quebras de linha). Os comentários do squad ficam; os novos são curtos e levam o id da pendência.
2. **Padronização só de forma.** As sugestões de conteúdo das análises de 09/11/2026 (métricas novas, fórmulas, perguntas reescritas) não foram aplicadas.
3. **Número do programa:** vale o do canvas homologado. Os planos que traziam outro número (PR1 no Redes de Inovação, PR2 no Desafios.gov, PR3 no Residência Tecnológica, PR4 no COMPET Superior, "CS." no COMPET Soluções, "PRx" no Pró-Startups Operação e no Centelha) passaram ao número do canvas, inclusive no cabeçalho da página.
4. **Custo pelo Quadro 10, mantendo o formato do squad** ("PAn.CE.Classe: regra"). O Quadro Consolidado (09/11) diz que transcrever a regra depois da classe é desnecessário; ela ficou, e acompanha a classe quando o Quadro 10 a muda.
5. **Títulos das métricas:** onde o squad já tinha título, ele ficou sem mudança de formatação (nada de itálico em texto que não mudou); só o Redes de Inovação, cujas métricas não tinham título, recebeu títulos propostos por nós, em itálico (P206).
6. **Itens sem código** no catálogo ficam no documento, sem código, e fora do `.oml`, como pendência da equipe de modelagem. Métrica sem nenhuma fonte com código fica fora do `.oml` (`metricas_fora`); pergunta incompleta demais (Pró-Startups Incubadoras PA8) fica fora (`pas_fora`).
7. **Atividades e saídas pelo sentido:** os canvas do squad usam o mesmo modelo (AC1 a AC5, SA1 a SA6), ligado a AC1, AC3, AC4, AC6, AC7 e SA1 a SA4, SA6, SA7 da ontologia; no Centelha, a gestão das bolsas do CNPq (AC7) foi ligada ao AC2, e a capacitação (AC6 e SA7) ficou fora (P205).
8. **Linhas em vermelho** do plano do Pró-Startups Incubadoras saíram, pela convenção do squad, com alteração controlada e comentário (P215).

Pendências do Squad 2: P196–P222 (canvas: Redes P196, Incubadoras P198, Operação P199–P200, Centelha P201–P205; plano: Redes P206–P207, Desafios P208, Residência P197 e P209–P210, Superior P211–P212, Soluções P213–P214, Incubadoras P215–P219, Operação P220–P221, Centelha P222; a P218 e a P219 valem para mais de um programa). Em 28/12: 27 abertas, 9 impedem (5 com a equipe de modelagem: itens e fontes sem código e capacitação sem instância; 4 com o squad: métricas sem fonte, PA8 do Incubadoras e perguntas sem resultado no canvas), 18 ressalvas; 19 para o squad e 8 com a equipe de modelagem. A próxima livre é a P223.

## Registro

| Data | O que |
|---|---|
| 28/12/2026 | **Os 8 programas padronizados e gerados (fase 1).** Canvas: Redes de Inovação, Desafios.gov, Pró-Startups Incubadoras e Pró-Startups Operação já seguiam o catálogo e mudaram pouco (grafia, colchetes, pontuação); o Centelha, na numeração anterior ao catálogo e à tabela final, foi padronizado por inteiro (66 linhas no relatório); os três COMPET não mudaram. Planos: os 8 padronizados (números de programa, prefixos, títulos, fontes com código e descrição abreviada, uma por métrica, Quadros 8 a 11, limitações numeradas), com os resultados do Pró-Startups Operação religados ao canvas de 05/12 (P220) e os custos recalculados pelo Quadro 10 no COMPET Superior, no Incubadoras e no Operação. Specs, `CONTEXTO.md` e o squad no `geral.json`; Redes de Inovação e Desafios.gov substituíram os `.oml` antigos, e os outros seis entraram no `description/bundle.oml`. owlReason 48/0. Pendências P196 a P222. |

Próximo: o squad confere os documentos padronizados e responde às pendências; a equipe de modelagem decide os números (P197, P201) e cria, com autorização, as instâncias que faltam (Anprotec, Usina Pernambucana de Inovação, CONFAP, Fundação CERTI, bolsas e bolsistas do CNPq, a capacitação do Centelha e as fontes Anprotec e Sistema Centelha). As fórmulas ficam como comentário no `PA_<SIGLA>.oml` (a do COMPET Soluções PA2.ME1); o detalhamento OpenMath segue adiado, como nos outros squads.
