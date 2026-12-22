# Squad 4: programas, documentos e registro

**Leia antes o [`METODO.md`](../METODO.md)**: o método, as decisões, as regras de pendência, o painel e o build são comuns a todos os squads e ficam lá. Aqui fica só o que é do Squad 4.
Criado em 22/12/2026, quando chegaram os canvas do squad com as respostas do líder aos comentários da revisão dos fatores externos.

## Pasta

```
modelagem-programas-llm/squad4/
├── CONTEXTO.md     este arquivo
├── _specs/         EspacoCiencia.json, eCRIA.json, PROUPE.json, Parqtel.json, PortoDigital.json, REPEPE.json
└── <SIGLA>/mudancas/   relatórios "como estava e como ficou" da padronização do canvas e do plano (JSON e PDF)

modelagem-programas-llm/documentos/squad4/   (fora do git)
└── Espaço Ciência/  Espaço ECRIA/  PROUPE/  Parqtel/  Porto Digital/  REPEPE/
```

Em `documentos/squad4/<programa>/` ficam, de cada programa: o canvas `[FE atualizados]` comentado pelo líder (como veio do squad), a versão `[FE atualizados][padronizado][revisão Claude]` (a usada hoje), o PNG dos fatores externos da revisão anterior, o plano de avaliação como veio do squad e a versão `[padronizado][revisão Claude]` dele (a usada hoje).

## Programas

| Pasta | Programa | PR | Fase | Documento usado | No repositório |
|---|---|---|---|---|---|
| EspacoCiencia | Museu Espaço Ciência e Observatório Astronômico do Alto da Sé | **PR31** (provisório, P94) | **1. Gerado, com pendências** | canvas v4 e plano, padronizados por nós | novo em 22/12 (`programasInfraestrutura/EspacoCiencia/`), canvas e plano |
| eCRIA | Espaços CRIA | PR5 (o plano usa PR11, P101) | **1. Gerado, com pendências** | canvas consolidado e plano final_ajustado, padronizados por nós | canvas e plano refeitos em 22/12 (o plano novo substituiu o `PA_eCRIA.oml` antigo) |
| PROUPE | PROUPE | PR9 | **1. Gerado, com pendências** | canvas Vfinal_Rastreabilidade e plano vfinal, padronizados por nós | canvas e plano refeitos em 22/12 (o plano novo substituiu o `PA_PROUPE.oml` antigo) |
| Parqtel | C.A.T. Parqtel | **PR32** (provisório, P110) | **1. Gerado, com pendências** | canvas e plano, padronizados por nós | novo em 22/12 (`programasInfraestrutura/Parqtel/`), canvas e plano |
| PortoDigital | Porto Digital | PR13 (o plano usa PR21, P116) | **1. Gerado, com pendências** | canvas v2 e plano Empreendedorismo, padronizados por nós | canvas refeito e plano novo em 22/12 |
| REPEPE | REPEPE | PR17 | **1. Gerado, com pendências** | canvas e plano, padronizados por nós | canvas e plano refeitos em 22/12 (o plano novo substituiu o `PA_REPEPE.oml` antigo) |

Fase: a do ciclo de cada programa (seção 9 do `METODO.md`). Todos estão em `programasInfraestrutura`. O PR17 aparecia em documentos antigos do Porto Digital, mas na ontologia é a REPEPE; o plano novo do Porto Digital usa o PR21, e o `.oml` segue como PR13 até o número ser confirmado (P116).

Até a modelagem dos planos novos, Espaços CRIA, PROUPE e REPEPE usavam `"plano_existente": true` na spec, para manter ligado o `PA_<pasta>.oml` antigo. A opção saiu das três specs quando os planos padronizados entraram no bloco `plano`.

## Decisões de 22/12/2026

1. **Padronizar tudo**, como no Museus: códigos do catálogo em parceiros, entradas e públicos (nas linhas de numeração própria, com a descrição abreviada do catálogo; no Espaços CRIA e no PROUPE, que já usavam o catálogo, fica o texto do squad e só muda o código errado), fatores externos da tabela final, colchetes e numeração corrigidos, siglas nos títulos das seções, alterações controladas (autor Claude) e um relatório "como estava e como ficou". Os comentários já respondidos saem; ficam só comentários curtos nos pontos em aberto, com o id da pendência.
2. **Itens sem código** no catálogo nem na ontologia ficam no documento, sem código, e **fora do `.oml`**, como pendência da equipe de modelagem (impede); as instâncias novas serão criadas depois, de uma vez.
3. **Planos antigos mantidos** enquanto os planos novos não eram modelados (opção `plano_existente` do `gerar_oml.py`). Valeu até a noite de 22/12, quando os planos padronizados foram modelados.
4. **Parqtel, FE.AM28:** fica só o texto da tabela final, com um comentário de que os sinônimos do fator cobrem a articulação com as prefeituras, como a do Recife, pedida pelo líder.
5. **Planos padronizados por nós, mantendo os números atuais** (22/12, noite): os planos chegaram sem a revisão da modelagem e foram padronizados como os canvas (códigos do catálogo, títulos das métricas em itálico, fontes com código e descrição abreviada, Quadros 9 a 11, limitações numeradas), com alterações controladas e um relatório "como estava e como ficou". Fica o número que o plano já traz (PR11 no Espaços CRIA, PR21 no Porto Digital, PR9 no PROUPE, PR17 na REPEPE); onde não havia número (Espaço Ciência) ou o número era de outro programa (Parqtel, com o PR1 do PBPG), entrou o do `.oml`. Fontes sem código no catálogo ficam no documento como "Fonte sem código no catálogo" e fora do `temFonte`.

Pendências do Squad 4: P94–P138 (canvas: Espaço Ciência P94–P100, Espaços CRIA P101–P103, PROUPE P104–P106, REPEPE P107–P109, Parqtel P110–P115, Porto Digital P116–P119; planos: Espaço Ciência P120–P122, REPEPE P123–P126, Porto Digital P127–P131, Espaços CRIA P132–P135, PROUPE P136–P138), mais a G5, que citava o Espaços CRIA (EN2.3 do canvas = EN2.6 da ontologia) e o Parqtel (EN2.3 Outros sistemas de informações, do catálogo, sem instância), e a G6 (FI3.8 DGP, do catálogo, sem instância; Parqtel), as duas resolvidas em 22/12. O plano do Parqtel não gerou pendência própria. Em 22/12, à noite: 45 abertas, 7 impedem (todas com a equipe de modelagem: itens sem código e atividades e saídas sem instância), 38 ressalvas; 33 para o squad e 12 com a equipe de modelagem. As próximas livres são a P139 e a G7.

## Registro

| Data | O que |
|---|---|
| 22/12/2026 | **Os 6 canvas padronizados e gerados (fase 1).** Partindo das versões `[FE atualizados]` com as respostas do líder, cada canvas ganhou a versão `[padronizado][revisão Claude]` (rejeitar tudo devolve o original, conferido parágrafo a parágrafo; o número de páginas não mudou) e um relatório "como estava e como ficou". Respostas do líder aplicadas: no Espaço Ciência, saem as linhas da manutenção e das ações itinerantes, o FE.OP4 fica e entra o FE.OP5 (políticas federais), e o FE.AM15 só estadual vira pendência da modelagem (P100); no PROUPE, entra o FE.OP4 (licenciaturas) e o FE.OP14 fica; no Parqtel, entra o FE.OP5 (Nova Indústria Brasil) e o FE.AM28 e o FE.AM29 ficam, com comentário; no Porto Digital, sai a linha das empresas embarcadas e o FE.AM15 fica. Correções de estrutura: colchetes do Espaços CRIA começavam em OB.ES0 (subiram um número, P103); Parqtel com colchetes "OBS1", longo prazo numerado como RE.MP e "ARE.CP3"; REPEPE com dois PU.DI3; PROUPE sem o AC7 (renumerado) e com RE.CP2 = RE.MP3 (P106); Porto Digital com a linha das IES sem número e colchetes "[OB.ES2] / [OB.ES3]". Os `.oml` antigos do Espaços CRIA, PROUPE, Porto Digital e REPEPE ligavam fatores externos antigos e, nos dois últimos, atividades e saídas pelo número; os novos ligam pelo sentido. `gerar_oml.py` ganhou a opção `plano_existente` (commit `81b5c09`). owlReason 48/0. Commit `77b3531`; painel republicado (versão `1797954298-4ce1`). |
| 22/12/2026 | **Os 6 planos padronizados e modelados.** Os planos chegaram do squad sem a revisão da modelagem; cada um ganhou a versão `[padronizado][revisão Claude]` (rejeitar tudo devolve o original, conferido parágrafo a parágrafo; os comentários do squad ficaram) e um relatório "como estava e como ficou". O que mudou: títulos das métricas em itálico (na REPEPE, os nomes que as métricas já tinham na ontologia; nos demais, propostos por nós); fontes com o código do catálogo e a descrição abreviada, uma por métrica, com os códigos próprios ligados pelo sentido (REPEPE PR17.FI1 → FI2.9; Porto Digital PR21.FI1 a FI10; Espaços CRIA FI4 e FI6); métodos com o código e o nome do Quadro 9; custo pelo Quadro 10 e risco pelo Quadro 11, com uma linha `PAn.RI` em cada pergunta; riscos e limitações numerados `PAn.LIk`, com as referências escritas por extenso; códigos e digitação corrigidos. Números: ficam os dos planos (PR11 no Espaços CRIA, PR21 no Porto Digital); o Espaço Ciência ganhou o PR31, e o Parqtel trocou o PR1 (do PBPG) pelo PR32. No Porto Digital, a PA1, que só citava o OB.Ge, ficou sem resultado associado (P128). Specs com o bloco `plano`; os planos novos de Espaços CRIA, PROUPE e REPEPE substituíram os `PA_*.oml` antigos, e Espaço Ciência, Parqtel e Porto Digital ganharam o primeiro. Fontes sem código no catálogo (P122, P125, P131, P135) e o FI3.8 do Parqtel (G6) ficaram fora do `temFonte`. Pendências P120 a P138 e G6; P94, P101, P110 e P116 passaram a citar os números dos planos. owlReason 48/0. Commit `c3a32ab`; painel republicado (versão `1797978016-a060`). |
| 22/12/2026 | **G5 e G6 resolvidas** (arquivos compartilhados de entradas e de fontes). EN2.3 a EN2.6 ganharam os textos do catálogo (Outros sistemas de informações; Dados e informações; Documentos, propostas e projetos dos proponentes; Desafios governamentais), o EN2.7 Sistema SISC&T do Ministério da Saúde foi criado e o EN5.7 saiu (o catálogo o deixa sem texto). O Espaços CRIA passou a ligar os sistemas de monitoramento ao EN2.3, e os softwares do Parqtel entraram como EN2.3. Fora do squad: a proposta preliminar e detalhada dos proponentes passou do EN5.7 ao EN2.5 no Cientista Arretado e no Solano Trindade; o Pernambucanas Inovadoras ficou no EN2.5, que no canvas dele já era Documentos, propostas e projetos dos proponentes. Criado o FI3.8 DGP (CNPq/MCTI), ligado à PA9.ME3 do Parqtel. owlReason 48/0. |

Próximo: o squad confere os canvas e os planos padronizados e responde às pendências; a equipe de modelagem cria, com autorização, as instâncias que faltam (museus e espaços culturais, emendas parlamentares, acervos, RH do Porto Digital, mentores, profissionais de TIC, cadeias produtivas, as atividades e saídas do Espaço Ciência, do Parqtel, do Porto Digital e da REPEPE e as fontes sem código dos planos). Fica para depois, decidido em 22/12, o detalhamento OpenMath das fórmulas (`metricas<SIGLA>/`): hoje elas só entram como comentário no `PA_<SIGLA>.oml`; 16 das 85 fórmulas do squad usam soma ou subtração, operações que o modelo ainda não tem, e as do Porto Digital e do PROUPE esperam as respostas do squad (P129, P138).
