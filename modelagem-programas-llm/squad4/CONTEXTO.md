# Squad 4: programas, documentos e registro

**Leia antes o [`METODO.md`](../METODO.md)**: o método, as decisões, as regras de pendência, o painel e o build são comuns a todos os squads e ficam lá. Aqui fica só o que é do Squad 4.
Criado em 22/12/2026, quando chegaram os canvas do squad com as respostas do líder aos comentários da revisão dos fatores externos.

## Pasta

```
modelagem-programas-llm/squad4/
├── CONTEXTO.md     este arquivo
├── _specs/         EspacoCiencia.json, eCRIA.json, PROUPE.json, Parqtel.json, PortoDigital.json, REPEPE.json
└── <SIGLA>/mudancas/   relatórios "como estava e como ficou" da padronização do canvas (JSON e PDF)

modelagem-programas-llm/documentos/squad4/   (fora do git)
└── Espaço Ciência/  Espaço ECRIA/  PROUPE/  Parqtel/  Porto Digital/  REPEPE/
```

Em `documentos/squad4/<programa>/` ficam, de cada programa: o canvas `[FE atualizados]` comentado pelo líder (como veio do squad), a versão `[FE atualizados][padronizado][revisão Claude]` (a usada hoje) e o PNG dos fatores externos da revisão anterior.

## Programas

| Pasta | Programa | PR | Fase | Documento usado | No repositório |
|---|---|---|---|---|---|
| EspacoCiencia | Museu Espaço Ciência e Observatório Astronômico do Alto da Sé | **PR31** (provisório, P94) | **1. Gerado, com pendências** | canvas v4, padronizado por nós; plano ainda não analisado | novo em 22/12 (`programasInfraestrutura/EspacoCiencia/`), só o canvas |
| eCRIA | Espaços CRIA | PR5 | **1. Gerado, com pendências** | canvas consolidado, padronizado por nós | canvas refeito em 22/12; o `PA_eCRIA.oml` antigo continua ligado |
| PROUPE | PROUPE | PR9 | **1. Gerado, com pendências** | canvas Vfinal_Rastreabilidade, padronizado por nós | canvas refeito em 22/12; o `PA_PROUPE.oml` antigo continua ligado |
| Parqtel | C.A.T. Parqtel | **PR32** (provisório, P110) | **1. Gerado, com pendências** | canvas padronizado por nós; plano ainda não analisado | novo em 22/12 (`programasInfraestrutura/Parqtel/`), só o canvas |
| PortoDigital | Porto Digital | PR13 | **1. Gerado, com pendências** | canvas v2, padronizado por nós | canvas refeito em 22/12; não há plano no repositório |
| REPEPE | REPEPE | PR17 | **1. Gerado, com pendências** | canvas padronizado por nós | canvas refeito em 22/12; o `PA_REPEPE.oml` antigo continua ligado |

Fase: a do ciclo de cada programa (seção 9 do `METODO.md`). Todos estão em `programasInfraestrutura`. O PR17 aparece em documentos do Porto Digital, mas na ontologia é a REPEPE; o Porto Digital segue como PR13 (P116).

Espaços CRIA, PROUPE e REPEPE usam `"plano_existente": true` na spec: o `gerar_oml.py` refaz só o canvas e mantém o `extends` e o `temPlanoAvaliacao` do `PA_<pasta>.oml` antigo, que cita os resultados pelo nome (os nomes RE.* continuam os mesmos). Os planos padronizados desses programas ainda vão ser analisados.

## Decisões de 22/12/2026

1. **Padronizar tudo**, como no Museus: códigos do catálogo em parceiros, entradas e públicos (nas linhas de numeração própria, com a descrição abreviada do catálogo; no Espaços CRIA e no PROUPE, que já usavam o catálogo, fica o texto do squad e só muda o código errado), fatores externos da tabela final, colchetes e numeração corrigidos, siglas nos títulos das seções, alterações controladas (autor Claude) e um relatório "como estava e como ficou". Os comentários já respondidos saem; ficam só comentários curtos nos pontos em aberto, com o id da pendência.
2. **Itens sem código** no catálogo nem na ontologia ficam no documento, sem código, e **fora do `.oml`**, como pendência da equipe de modelagem (impede); as instâncias novas serão criadas depois, de uma vez.
3. **Planos antigos mantidos** enquanto os planos novos não são modelados (opção `plano_existente` do `gerar_oml.py`).
4. **Parqtel, FE.AM28:** fica só o texto da tabela final, com um comentário de que os sinônimos do fator cobrem a articulação com as prefeituras, como a do Recife, pedida pelo líder.

Pendências do Squad 4: P94–P119 (Espaço Ciência P94–P100, Espaços CRIA P101–P103, PROUPE P104–P106, REPEPE P107–P109, Parqtel P110–P115, Porto Digital P116–P119), mais a G5, que passou a citar o Espaços CRIA (EN2.3 do canvas = EN2.6 da ontologia) e o Parqtel (EN2.3 Outros sistemas de informações, do catálogo, sem instância). Em 22/12: 26 abertas, 7 impedem (todas com a equipe de modelagem: itens sem código e atividades e saídas sem instância), 19 ressalvas; 18 para o squad e 8 com a equipe de modelagem. A próxima pendência livre é a P120.

## Registro

| Data | O que |
|---|---|
| 22/12/2026 | **Os 6 canvas padronizados e gerados (fase 1).** Partindo das versões `[FE atualizados]` com as respostas do líder, cada canvas ganhou a versão `[padronizado][revisão Claude]` (rejeitar tudo devolve o original, conferido parágrafo a parágrafo; o número de páginas não mudou) e um relatório "como estava e como ficou". Respostas do líder aplicadas: no Espaço Ciência, saem as linhas da manutenção e das ações itinerantes, o FE.OP4 fica e entra o FE.OP5 (políticas federais), e o FE.AM15 só estadual vira pendência da modelagem (P100); no PROUPE, entra o FE.OP4 (licenciaturas) e o FE.OP14 fica; no Parqtel, entra o FE.OP5 (Nova Indústria Brasil) e o FE.AM28 e o FE.AM29 ficam, com comentário; no Porto Digital, sai a linha das empresas embarcadas e o FE.AM15 fica. Correções de estrutura: colchetes do Espaços CRIA começavam em OB.ES0 (subiram um número, P103); Parqtel com colchetes "OBS1", longo prazo numerado como RE.MP e "ARE.CP3"; REPEPE com dois PU.DI3; PROUPE sem o AC7 (renumerado) e com RE.CP2 = RE.MP3 (P106); Porto Digital com a linha das IES sem número e colchetes "[OB.ES2] / [OB.ES3]". Os `.oml` antigos do Espaços CRIA, PROUPE, Porto Digital e REPEPE ligavam fatores externos antigos e, nos dois últimos, atividades e saídas pelo número; os novos ligam pelo sentido. `gerar_oml.py` ganhou a opção `plano_existente`. owlReason 48/0. |

Próximo: o squad confere os canvas padronizados e responde às pendências; a equipe de modelagem cria, com autorização, as instâncias que faltam (museus e espaços culturais, emendas parlamentares, acervos, RH do Porto Digital, mentores, profissionais de TIC, cadeias produtivas, e as atividades e saídas do Espaço Ciência, do Parqtel, do Porto Digital e da REPEPE). Depois, a análise dos planos padronizados.
