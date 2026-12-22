"""Gera <SIGLA>.oml e PA_<SIGLA>.oml a partir de modelagem-programas-llm/squad<N>/_specs/<SIGLA>.json
e reconstrói o painel.

Uso (na raiz do repositório):
    python -I modelagem-programas-llm/ferramentas/gerar_oml.py AMD [BFP ...]   gera os programas indicados e o painel
    python -I modelagem-programas-llm/ferramentas/gerar_oml.py --painel         só reconstrói painel/pendencias.json

Os squads, a ordem dos programas e as pendências do catálogo × ontologia ficam em modelagem-programas-llm/geral.json.
A especificação de cada programa é escrita à mão a partir do canvas e do plano (ver modelagem-programas-llm/METODO.md)
e fica na pasta do squad dele (squad1/_specs/, squad3/_specs/...). A sigla não pode se repetir entre squads.
O script confere cada código contra as instâncias que existem em description/ e para se algo não bate.
Os .oml são gravados com LF; se o arquivo já existe com CRLF (como o BFP e o BPP no repositório), o CRLF é mantido.
Spec sem "plano" e com "plano_existente": true: o <SIGLA>.oml continua ligado ao PA_<pasta>.oml que já existe
(extends e temPlanoAvaliacao), sem regerá-lo; serve para refazer só o canvas de um programa que tem plano antigo.
"""
import json, pathlib, re, sys, datetime

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = pathlib.Path(__file__).resolve().parents[2]          # raiz do repositório
BASE = RAIZ / 'modelagem-programas-llm'                      # specs, geral.json e painel
DESC = RAIZ / 'src/oml/secti.pe.gov.br/indicador_cti/description'
IRI = 'http://secti.pe.gov.br/indicador_cti/description'
GERAL = BASE / 'geral.json'
PAINEL = BASE / 'painel/pendencias.json'
ALIAS = {'atividadesChave': 'atividadeChave', 'saidas': 'saida'}
PASTAS = ['parceirosChave', 'entradas', 'publicosAlvo', 'fontesInformacao']


def indice():
    """código -> (iri do arquivo, alias, base:nome) das instâncias compartilhadas."""
    idx = {}
    arquivos = [p for d in PASTAS for p in sorted((DESC / d).glob('*.oml'))]
    arquivos += [DESC / 'fatoresExternos/fatoresExternos.oml', DESC / 'atividadesChave.oml', DESC / 'saidas.oml']
    for f in arquivos:
        rel = f.relative_to(DESC).with_suffix('').as_posix()
        alias = ALIAS.get(f.stem, f.stem)
        txt = f.read_text(encoding='utf-8')
        for m in re.finditer(r'instance\s+(\S+)\s*:\s*\S+\s*\[(.*?)\]', txt, re.S):
            nome = re.search(r'base:nome\s+"([^"]*)"', m.group(2))
            idx[m.group(1)] = (f'{IRI}/{rel}#', alias, nome.group(1) if nome else '')
    return idx


def s(txt):
    """texto seguro para string OML."""
    t = ' '.join(str(txt).split())
    t = re.sub(r'"([^"]*)"', '“\\1”', t)
    return t.replace('"', '”').replace('\\', '/')


class Erro(Exception):
    pass


def geral():
    return json.loads(GERAL.read_text(encoding='utf-8'))


def escrever(arq, txt):
    """grava com LF, mas mantém o CRLF de um arquivo que já existe com CRLF."""
    nl = '\r\n' if arq.exists() and b'\r\n' in arq.read_bytes() else '\n'
    arq.write_text(txt, encoding='utf-8', newline=nl)


def spec(sig, g):
    """caminho da spec do programa, procurando na pasta de cada squad."""
    achados = [BASE / sq['pasta'] / '_specs' / f'{sig}.json' for sq in g['squads']]
    achados = [f for f in achados if f.exists()]
    if len(achados) > 1:
        raise Erro(f'{sig} tem spec em mais de um squad: ' + ', '.join(str(f.relative_to(RAIZ)) for f in achados))
    return achados[0] if achados else None


def gerar(sig, idx, g):
    f = spec(sig, g)
    if not f:
        raise Erro(f'{sig}: nenhuma spec em ' + ', '.join(f"modelagem-programas-llm/{sq['pasta']}/_specs/" for sq in g['squads']))
    sp = json.loads(f.read_text(encoding='utf-8'))
    pr, nome, cat = sp['pr'], sp['nome'], sp['categoria']
    pasta = sp.get('pasta', sig)
    base_iri = f'{IRI}/programas/{cat}/{pasta}'
    usados, linhas_pend, erros = {}, [], []

    def ref(code, tipo):
        if code not in idx:
            erros.append(f'{tipo} {code} não existe em description/')
            return None
        iri, alias, _ = idx[code]
        if tipo == 'FE' and not iri.endswith('fatoresExternos/fatoresExternos#'):
            erros.append(f'FE {code} não é do catálogo novo')
        usados[iri] = alias
        return f'{alias}:{code}'

    def nota(it):
        out = []
        if it.get('pend'):
            rot = 'PENDENTE' if it.get('excluir') else 'RESSALVA'
            out.append(f"\t\t// {rot} ({it['pend']}): {it.get('local', '')} {s(it.get('texto', ''))}".rstrip())
        return out

    # ---------- canvas ----------
    blocos = []
    for chave, prop, tipo in (('parceiros', 'possuiParceiros', 'PC'), ('fe', 'condicionadoPor', 'FE'),
                              ('entradas', 'recebeEntradas', 'EN'), ('atividades', 'executa', 'AC'),
                              ('saidas', 'geraSaidas', 'SA')):
        refs, coments = [], []
        for it in sp.get(chave, []):
            it = it if isinstance(it, dict) else {'code': it}
            coments += nota(it)
            if it.get('excluir'):
                continue
            r = ref(it['code'], tipo)
            if r:
                refs.append(r)
        blocos += coments
        if refs:
            blocos.append(f'\t\tcanvas:{prop} ' + ', '.join(refs))
    re_codes = [r['code'] for r in sp['re']]
    oe_codes = list(sp['oe'].keys())
    for r in sp['re']:
        for o in r['ob']:
            if o not in sp['oe']:
                erros.append(f"{r['code']} cita {o}, que não existe")
    for o in oe_codes:
        if not any(o in r['ob'] for r in sp['re']):
            erros.append(f'{o} não está associado a nenhum resultado')

    tem_plano = bool(sp.get('plano'))
    pa_alias = f'PA_{pasta}'
    plano_antigo = not tem_plano and sp.get('plano_existente')
    if plano_antigo and not (DESC / 'programas' / cat / pasta / f'{pa_alias}.oml').exists():
        erros.append(f'plano_existente: {pa_alias}.oml não existe em programas/{cat}/{pasta}/')
    L = [f'description <{base_iri}/{pasta}#> as {pasta} {{', '']
    if tem_plano or plano_antigo:
        L.append(f'\textends <{base_iri}/{pa_alias}#> as {pa_alias}')
    corpo = []
    corpo.append(f"\t// Fonte: {sp['fonte_canvas']}")
    corpo.append(f'\tinstance Canvas{pr} : canvas:canvas [')
    corpo.append(f'\t\tbase:nome "Canvas do {s(nome)}"')
    corpo.append(f'\t\tbase:id "C-{pr}"')
    corpo.append(f"\t\tbase:versao \"{sp['canvas_versao']}\"")
    corpo += blocos
    corpo.append('\t\tcanvas:produzResultados ' + ', '.join(re_codes))
    corpo.append('\t\tcanvas:buscaAtingirGeral OB.GE')
    corpo.append('\t\tcanvas:buscaAtingirEspecifico ' + ', '.join(oe_codes))
    corpo.append('\t]')
    corpo.append('')
    corpo.append(f'\tinstance {pr} : programa:programaCTI [')
    corpo.append(f'\t\tbase:nome "{s(sp.get("nome_programa", nome))}"')
    corpo.append(f'\t\tbase:descricao "{s(sp["descricao"])}"')
    corpo.append(f'\t\tbase:id "{pr}"')
    corpo.append(f'\t\tprograma:temCanvas Canvas{pr}')
    if plano_antigo:
        corpo.append('\t\t// plano antigo, mantido até o plano novo ser modelado')
    if tem_plano or plano_antigo:
        corpo.append(f'\t\tprograma:temPlanoAvaliacao {pa_alias}:PAV1')
    corpo.append('\t]')
    corpo.append('')
    corpo.append(f'\t// Relações {sig} --> Público-alvo')
    for tipo in ('direto', 'indireto'):
        for it in [p for p in sp['publicos'] if p['tipo'] == tipo]:
            corpo += [l.replace('\t\t', '\t', 1) for l in nota(it)]
            if it.get('excluir'):
                continue
            r = ref(it['code'], 'PU')
            if not r:
                continue
            corpo += [f"\trelation instance {pr}.direcionadoA.{it['code']} : canvas:direcionadoA [",
                      f'\t\tfrom Canvas{pr}', f'\t\tto {r}', f'\t\tbase:tipo "{tipo}"', '\t]']
    corpo += ['', '\t// Objetivo Geral', '\tinstance OB.GE : canvas:ObjetivoGeral [',
              f'\t\tbase:nome "{s(sp["og"])}"', f'\t\tbase:id "OB.GE - {sig}"', '\t]', '', '\t// Objetivos Específicos']
    for o, txt in sp['oe'].items():
        alvo = [r['code'] for r in sp['re'] if o in r['ob']]
        corpo += [f'\tinstance {o} : canvas:ObjetivoEspecifico [', f'\t\tbase:nome "{s(txt)}"',
                  f'\t\tbase:id "{o} - {sig}"', '\t\tcanvas:buscaAtingir ' + ', '.join(alvo), '\t]']
    corpo += ['', '\t// Resultados Esperados']
    rot = {'curto': 'Curto Prazo', 'médio': 'Médio Prazo', 'longo': 'Longo Prazo'}
    ult = None
    for r in sp['re']:
        if r['prazo'] != ult:
            corpo.append(f"\t// {rot[r['prazo']]} {sp.get('janelas', {}).get(r['prazo'], '')}".rstrip())
            ult = r['prazo']
        if r.get('pend'):
            corpo.append(f"\t// RESSALVA ({r['pend']}): {s(r.get('texto', ''))}")
        corpo += [f"\tinstance {r['code']} : canvas:ResultadoEsperado [", f"\t\tbase:nome \"{s(r['nome'])}\"",
                  f"\t\tbase:id \"{r['code']} - {sig}\"", f"\t\tcanvas:prazo \"{r['prazo']}\"", '\t]']
    corpo.append('}')
    for iri, alias in sorted(usados.items(), key=lambda x: x[1]):
        L.append(f'\textends <{iri}> as {alias}')
    L += ['\tuses <http://secti.pe.gov.br/indicador_cti/vocabulary/base#> as base',
          '\tuses <http://secti.pe.gov.br/indicador_cti/vocabulary/DesignAvaliacao/canvas#> as canvas',
          '\tuses <http://secti.pe.gov.br/indicador_cti/vocabulary/programa#> as programa', '']
    prog_txt = '\n'.join(L + corpo) + '\n'

    # ---------- plano ----------
    pa_txt = None
    if tem_plano:
        pl = sp['plano']
        usados_pa = {}
        mets = {m['code']: m for m in pl['metricas']}
        citadas = set()
        for q in pl['pas']:
            for m in q.get('metricas', []):
                if m not in mets:
                    erros.append(f"{q['code']} cita a métrica {m}, que não foi declarada")
                citadas.add(m)
            for r in q.get('re', []):
                if r not in re_codes:
                    erros.append(f"{q['code']} cita {r}, que não existe no canvas")
        for m in mets:
            if m not in citadas:
                erros.append(f'métrica {m} declarada e não citada por nenhuma pergunta')
        P = [f'description <{base_iri}/{pa_alias}#> as {pa_alias} {{', '']
        C = [f"\t// Fonte: {sp['fonte_plano']}",
             '\tinstance PAV1 : planoAvaliacao:planoAvaliacao [',
             f'\t\tbase:nome "Plano de Avaliação do {s(nome)}"', f'\t\tbase:id "PA-{pr}"',
             f"\t\tbase:versao \"{pl['versao']}\"",
             '\t\tplanoAvaliacao:temQuestaoAvaliacao ' + ', '.join(q['code'] for q in pl['pas']), '\t]', '',
             '\t// Perguntas de Avaliação (PA)']
        for q in pl['pas']:
            for p in q.get('pend', []):
                C.append(f"\t// {'PENDENTE' if p.get('excluir') else 'RESSALVA'} ({p['id']}): {s(p['texto'])}")
            C += [f"\tinstance {q['code']} : planoAvaliacao:questaoAvaliacao [", f"\t\tbase:nome \"{s(q['nome'])}\"",
                  f"\t\tbase:id \"{q['code']} - {sig}\""]
            if q.get('custo'):
                C.append(f"\t\tplanoAvaliacao:custo \"{q['custo']}\"")
            if q.get('risco'):
                C.append(f"\t\tplanoAvaliacao:risco \"{q['risco']}\"")
            if q.get('metricas'):
                C.append('\t\tplanoAvaliacao:temMetrica ' + ', '.join(q['metricas']))
            if q.get('es'):
                C.append(f"\t\tplanoAvaliacao:temEscopo {q['code']}.ES")
            if q.get('ma'):
                C.append('\t\tplanoAvaliacao:temMetodologia ' + ', '.join(f"{q['code']}.{m['code']}" for m in q['ma']))
            if q.get('li'):
                C.append('\t\tplanoAvaliacao:temLimitacao ' + ', '.join(f"{q['code']}.LI{i + 1}" for i in range(len(q['li']))))
            for r in q.get('re', []):
                C.append(f'\t\tplanoAvaliacao:alinhaComResultado {pasta}:{r}')
            C.append('\t]')
        ultpa = None
        for m in pl['metricas']:
            pa = m['code'].split('.')[0]
            if pa != ultpa:
                C += ['', f'\t// Métricas - {pa}']
                ultpa = pa
            if not m.get('fontes'):
                erros.append(f"métrica {m['code']} sem fonte (temFonte exige pelo menos 1)")
            if isinstance(m.get('pend'), list):  # várias marcas: [{"id", "texto", "excluir"}]
                for p in m['pend']:
                    C.append(f"\t// {'PENDENTE' if p.get('excluir') else 'RESSALVA'} ({p['id']}): {s(p['texto'])}")
            elif m.get('pend'):
                C.append(f"\t// RESSALVA ({m['pend']}): {s(m.get('texto', ''))}")
            if m.get('formula'):
                C.append(f"\t// Fórmula: {s(m['formula'])}")
            fontes = []
            for fi in m.get('fontes', []):
                if fi not in idx:
                    erros.append(f"{m['code']}: fonte {fi} não existe")
                    continue
                iri, alias, _ = idx[fi]
                usados_pa[iri] = alias
                fontes.append(f'{alias}:{fi}')
            C += [f"\tinstance {m['code']} : metricas:metrica [", f"\t\tbase:nome \"{s(m['nome'])}\"",
                  f"\t\tbase:descricao \"{s(m['descricao'])}\"", f"\t\tbase:id \"{m['code']} - {sig}\"",
                  '\t\tmetricas:temFonte ' + ', '.join(fontes), '\t]']
        C += ['', '\t// Escopos e métodos']
        for q in pl['pas']:
            if q.get('es'):
                C += [f"\tinstance {q['code']}.ES : planoAvaliacao:escopo [", f"\t\tbase:descricao \"{s(q['es'])}\"",
                      f"\t\tbase:id \"{q['code']}.ES - {sig}\"", '\t]']
            for mt in q.get('ma', []):
                C += [f"\tinstance {q['code']}.{mt['code']} : planoAvaliacao:metodoAvaliacao [",
                      f"\t\tbase:descricao \"{s(mt['nome'])}\"", f"\t\tbase:id \"{q['code']}.{mt['code']} - {sig}\"", '\t]']
        lis = [(q['code'], i, t) for q in pl['pas'] for i, t in enumerate(q.get('li', []))]
        if lis:
            C += ['', '\t// Limitações']
            for qc, i, t in lis:
                C += [f'\tinstance {qc}.LI{i + 1} : planoAvaliacao:limitacao [', f'\t\tbase:descricao "{s(t)}"', '\t]']
        C.append('}')
        for iri, alias in sorted(usados_pa.items(), key=lambda x: x[1]):
            P.append(f'\textends <{iri}> as {alias}')
        P += [f'\textends <{base_iri}/{pasta}#> as {pasta}',
              '\tuses <http://secti.pe.gov.br/indicador_cti/vocabulary/base#> as base',
              '\tuses <http://secti.pe.gov.br/indicador_cti/vocabulary/DesignAvaliacao/planoAvaliacao#> as planoAvaliacao',
              '\tuses <http://secti.pe.gov.br/indicador_cti/vocabulary/DesignAvaliacao/metricas#> as metricas', '']
        pa_txt = '\n'.join(P + C) + '\n'

    if erros:
        raise Erro(f'{sig}:\n  - ' + '\n  - '.join(erros))
    destino = DESC / 'programas' / cat / pasta
    destino.mkdir(parents=True, exist_ok=True)
    escrever(destino / f'{pasta}.oml', prog_txt)
    print(f'{sig}: escrito {destino / (pasta + ".oml")}')
    if pa_txt:
        escrever(destino / f'{pa_alias}.oml', pa_txt)
        print(f'{sig}: escrito {destino / (pa_alias + ".oml")}')
    for f in (f'{pasta}', pa_alias if (pa_txt or plano_antigo) else None):
        if f:
            inc = f'includes <{base_iri}/{f}#>'
            if inc not in (DESC / 'bundle.oml').read_text(encoding='utf-8'):
                print(f'  ! falta no bundle: {inc}')
    # conferência visual: texto do documento x nome da instância
    for chave in ('parceiros', 'entradas', 'publicos', 'fe', 'atividades', 'saidas'):
        for it in sp.get(chave, []):
            it = it if isinstance(it, dict) else {'code': it}
            if it.get('excluir') or 'code' not in it:
                continue
            doc = it.get('doc', '')
            print(f"  {chave[:4]} {it.get('local', it['code']):>8} -> {it['code']:<8} {idx.get(it['code'], ('', '', '?'))[2][:70]}"
                  + (f'   | doc: {doc[:60]}' if doc else ''))


def cobertura(sp):
    """quantos itens do documento entraram no .oml, por seção."""
    def conta(lista):
        lista = [x if isinstance(x, dict) else {'code': x} for x in lista]
        return len(lista), sum(1 for x in lista if not x.get('excluir'))
    c = []
    for chave, rot in (('parceiros', 'Parceiros'), ('fe', 'Fatores externos'), ('entradas', 'Entradas'),
                       ('atividades', 'Atividades'), ('saidas', 'Saídas'), ('publicos', 'Públicos-alvo')):
        d, o = conta(sp.get(chave, []))
        c.append({'secao': rot, 'doc': d, 'oml': o, 'grupo': 'Canvas'})
    c.append({'secao': 'Objetivos específicos', 'doc': len(sp['oe']), 'oml': len(sp['oe']), 'grupo': 'Canvas'})
    c.append({'secao': 'Resultados', 'doc': len(sp['re']), 'oml': len(sp['re']), 'grupo': 'Canvas'})
    pl = sp.get('plano')
    if pl:
        fora = pl.get('pas_fora', [])
        n = len(pl['pas']) + len(fora)
        comp = sum(1 for q in pl['pas'] if q.get('metricas') and q.get('es') and q.get('ma') and q.get('custo') and q.get('risco'))
        c.append({'secao': 'Perguntas', 'doc': n, 'oml': len(pl['pas']), 'grupo': 'Plano'})
        c.append({'secao': 'Perguntas completas', 'doc': n, 'oml': comp, 'grupo': 'Plano'})
        mf = len(pl.get('metricas_fora', []))
        c.append({'secao': 'Métricas', 'doc': len(pl['metricas']) + mf, 'oml': len(pl['metricas']), 'grupo': 'Plano'})
    return c


def painel(g):
    squads, progs, pends = [], [], list(g['pendencias'])
    for sq in g['squads']:
        for sig in sq['ordem']:
            f = spec(sig, g)
            if f:
                if f.parent.parent.name != sq['pasta']:
                    raise Erro(f"{sig} está na ordem do {sq['nome']}, mas a spec está em {f.relative_to(RAIZ)}")
                sp = json.loads(f.read_text(encoding='utf-8'))
                p = sp['painel']
                pasta = sp.get('pasta', sig)
                arqs = [f"programas/{sp['categoria']}/{pasta}/{pasta}.oml"]
                if sp.get('plano') or sp.get('plano_existente'):
                    arqs.append(f"programas/{sp['categoria']}/{pasta}/PA_{pasta}.oml")
                p.update({'sigla': sig, 'nome': sp['nome_doc'] if sp.get('nome_doc') else sp['nome'], 'pr': sp['pr'],
                          'cobertura': cobertura(sp), 'arquivos': arqs})
                pends += sp.get('pendencias', [])
            else:
                p = next(x for x in sq['programas'] if x['sigla'] == sig)
            p['squad'] = sq['id']
            progs.append(p)
        squads.append({k: sq[k] for k in ('id', 'nome', 'pasta', 'nota')} | {'programas': list(sq['ordem'])})
    siglas = [p['sigla'] for p in progs]
    dup = {s for s in siglas if siglas.count(s) > 1}
    if dup:
        raise Erro(f'sigla em mais de um squad: {dup}')
    ids = [x['id'] for x in pends]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise Erro(f'ids de pendência repetidos: {dup}')
    prs = [p['pr'] for p in progs if p.get('pr')]
    for pr in sorted({x for x in prs if prs.count(x) > 1}):
        print(f"  ! {pr} usado por mais de um programa: {', '.join(p['sigla'] for p in progs if p.get('pr') == pr)}")
    hoje = datetime.date.today().isoformat()
    PAINEL.write_text(json.dumps({'atualizado': hoje, 'squads': squads, 'programas': progs, 'pendencias': pends},
                                 ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'painel: {len(squads)} squads, {len(progs)} programas, {len(pends)} pendências')


if __name__ == '__main__':
    args = sys.argv[1:]
    try:
        g = geral()
        if args and args != ['--painel']:
            idx = indice()
            for sig in args:
                gerar(sig, idx, g)
        painel(g)
    except Erro as e:
        print('ERRO', e)
        sys.exit(1)
