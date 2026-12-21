"""Converte <PROG>.plano.aceito.txt (tabela do plano, saída do extrair.py) num rascunho do bloco "plano" da spec.
Uso (na raiz do repositório):
    python -I modelagem-programas-llm/ferramentas/plano2spec.py <arquivo.aceito.txt> > rascunho.json
Imprime também, em stderr, o que não reconheceu. O rascunho é revisado à mão antes de ir para a spec.
"""
import json, re, sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
txt = open(sys.argv[1], encoding='utf-8').read()
linhas = [l for l in txt.split('\n') if l.startswith('|')][1:]
pas, mets, avisos = [], [], []
cur = None
CLS = {'alto': 'Alto', 'médio': 'Médio', 'medio': 'Médio', 'baixo': 'Baixo'}

for l in linhas:
    cel = [c.strip() for c in l.strip().strip('|').split(' | ')]
    while len(cel) < 4:
        cel.append('')
    c0 = cel[0]
    m = re.match(r'(PA\d+)\.\s*(.*)', c0, re.S)
    if m:
        partes = [p.strip() for p in m.group(2).split('¶')]
        res = re.findall(r'PR\d+\.(RE\.[A-Z]{2}\d+)', m.group(2))
        nome = ' '.join(p for p in partes if not p.startswith('[')).strip()
        cur = {'code': m.group(1), 'nome': nome, 're': res, 'metricas': [], 'es': '', 'ma': [], 'custo': '', 'risco': '', 'li': [], 'obs': []}
        pas.append(cur)
    elif c0:
        avisos.append(f'col0 não reconhecida: {c0[:80]}')
    if cur is None:
        continue
    # métricas
    met = None
    for p in [x.strip() for x in cel[1].split('¶') if x.strip()]:
        mm = re.match(r'(PA\d+\.ME\d+)\.\s*(.*)', p)
        mf = re.match(r'(PA\d+\.ME\d+)\.\s*(FI\d+\.\d+)\s*(.*)', p)
        if mf:
            if met is None or met['code'] != mf.group(1):
                avisos.append(f'fonte de outra métrica: {p[:80]}')
                continue
            met['fontes'].append(mf.group(2))
        elif mm:
            corpo = mm.group(2)
            if ':' in corpo:
                nome, desc = corpo.split(':', 1)
            else:
                nome, desc = corpo, ''
            met = {'code': mm.group(1), 'nome': nome.strip(), 'descricao': desc.strip(), 'fontes': [], 'extra': []}
            mets.append(met)
            cur['metricas'].append(mm.group(1))
        elif p.startswith('⟦'):
            if met is None:
                avisos.append(f'fórmula sem métrica: {p[:80]}')
            else:
                met['formula'] = p.strip('⟦⟧')
        elif met is not None:
            met['extra'].append(p)
        else:
            avisos.append(f'texto solto na coluna de métricas ({cur["code"]}): {p[:80]}')
    # escopo e método
    for p in [x.strip() for x in cel[2].split('¶') if x.strip()]:
        me = re.match(r'PA\d+\.ES\.?\s*(.*)', p)
        mm = re.match(r'PA\d+\.(MA\d+)\.?\s*(.*)', p)
        if me:
            cur['es'] = me.group(1).strip()
        elif mm:
            cur['ma'].append({'code': mm.group(1), 'nome': mm.group(2).strip()})
        else:
            cur['obs'].append('ES/MA: ' + p)
    # custo, risco, limitação
    for p in [x.strip() for x in cel[3].split('¶') if x.strip()]:
        mc = re.match(r'PA\d+\.CE\.?\s*(\w+)(.*)', p)
        mr = re.match(r'PA\d+\.RI\.?\s*(\w+)(.*)', p)
        ml = re.match(r'PA\d+\.LI\d+\.?\s*(.*)', p)
        if mc:
            cur['custo'] = CLS.get(mc.group(1).lower(), mc.group(1))
            if mc.group(2).strip():
                cur['obs'].append('CE: ' + mc.group(2).strip())
        elif mr:
            cur['risco'] = CLS.get(mr.group(1).lower(), mr.group(1))
            if mr.group(2).strip():
                cur['obs'].append('RI: ' + mr.group(2).strip())
        elif ml:
            cur['li'].append(ml.group(1).strip())
        else:
            cur['obs'].append('CE/RI/LI: ' + p)

for q in pas:
    for k in ('es', 'custo', 'risco'):
        if not q[k]:
            del q[k]
    for k in ('ma', 'li', 'obs', 'metricas'):
        if not q[k]:
            del q[k]
for m in mets:
    if not m['extra']:
        del m['extra']
    if not m['fontes']:
        avisos.append(f"{m['code']} sem fonte")
print(json.dumps({'pas': pas, 'metricas': mets}, ensure_ascii=False, indent=1))
for a in avisos:
    print('AVISO', a, file=sys.stderr)
