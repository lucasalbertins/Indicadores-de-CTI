"""Extrai um .docx em texto: leitura aceita (inserções ficam, exclusões saem), leitura marcada
([+inserido+] [-excluído-], {cor:texto} para fonte colorida) e os comentários com o trecho ancorado.

Uso (na raiz do repositório):
    python -I modelagem-programas-llm/ferramentas/extrair.py <arquivo.docx> <prefixo_de_saida>

Os documentos ficam em modelagem-programas-llm/documentos/squadN/<programa>/ (fora do git). O arquivo pode ser
dado pelo caminho completo ou relativo a documentos/ (ex.: "squad3/AMD/Canvas ... .docx").
Gera <prefixo>.aceito.txt, <prefixo>.marcado.txt e <prefixo>.comentarios.txt. O de comentários traz o nome
de quem comentou: grave a saída FORA do repositório (numa pasta temporária)."""
import sys, zipfile, re, pathlib
import xml.etree.ElementTree as ET

sys.stdout.reconfigure(encoding='utf-8')
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
MM = '{http://schemas.openxmlformats.org/officeDocument/2006/math}'


def omml(el):
    """Converte uma equação do Word (OMML) em texto linear legível."""
    t = el.tag
    kids = list(el)

    def sub(name):
        c = el.find(MM + name)
        return '' if c is None else ''.join(omml(k) for k in c)
    if t == MM + 't':
        return el.text or ''
    if t == W + 'del':
        return ''
    if t == MM + 'r' and el.find(W + 'rPr/' + W + 'del') is not None:
        return ''
    if t == MM + 'f':
        return '(' + sub('num') + ') / (' + sub('den') + ')'
    if t == MM + 'sSub':
        return sub('e') + '_' + sub('sub')
    if t == MM + 'sSup':
        return sub('e') + '^' + sub('sup')
    if t == MM + 'sSubSup':
        return sub('e') + '_' + sub('sub') + '^' + sub('sup')
    if t == MM + 'd':
        return '(' + ', '.join(''.join(omml(k) for k in e) for e in el.findall(MM + 'e')) + ')'
    if t == MM + 'nary':
        chr_ = el.find(MM + 'naryPr/' + MM + 'chr')
        op = chr_.get(MM + 'val') if chr_ is not None else '∫'
        return op + '[' + sub('sub') + '→' + sub('sup') + '](' + sub('e') + ')'
    if t == MM + 'rad':
        return 'raiz(' + sub('e') + ')'
    if t in (MM + 'rPr', MM + 'ctrlPr', MM + 'fPr', MM + 'dPr', MM + 'naryPr', MM + 'sSubPr', MM + 'sSupPr', MM + 'oMathParaPr'):
        return ''
    return ''.join(omml(k) for k in kids)
CORES_NEUTRAS = {None, 'auto', '000000', '0D0D0D', '1F1F1F', '262626', '404040'}


def cor(r):
    rpr = r.find(W + 'rPr')
    if rpr is None:
        return None
    c = rpr.find(W + 'color')
    return None if c is None else c.get(W + 'val')


class Leitor:
    def __init__(self):
        self.abertos = {}   # comment id -> lista de pedaços
        self.ancoras = {}

    def run_txt(self, r, deleted=False):
        out = []
        for n in r.iter():
            if n.tag in (W + 't', W + 'delText'):
                out.append(n.text or '')
            elif n.tag == W + 'tab':
                out.append('\t')
            elif n.tag in (W + 'br', W + 'cr'):
                out.append(' / ')
        return ''.join(out)

    def par(self, p):
        """devolve (aceito, marcado)"""
        ac, mk = [], []

        def walk(el, modo):
            for ch in el:
                t = ch.tag
                if t == W + 'commentRangeStart':
                    self.abertos[ch.get(W + 'id')] = []
                elif t == W + 'commentRangeEnd':
                    i = ch.get(W + 'id')
                    self.ancoras[i] = ''.join(self.abertos.pop(i, []))
                elif t == W + 'r':
                    s = self.run_txt(ch)
                    if not s:
                        continue
                    c = cor(ch)
                    if modo == 'del':
                        mk.append('[-' + s + '-]')
                    else:
                        ac.append(s)
                        for buf in self.abertos.values():
                            buf.append(s)
                        tag = s if c in CORES_NEUTRAS else '{' + c + ':' + s + '}'
                        mk.append('[+' + tag + '+]' if modo == 'ins' else tag)
                elif t in (MM + 'oMath', MM + 'oMathPara'):
                    s = '⟦' + omml(ch).strip() + '⟧'
                    ac.append(s); mk.append(s)
                    for buf in self.abertos.values():
                        buf.append(s)
                elif t == W + 'ins':
                    walk(ch, 'ins')
                elif t == W + 'del':
                    walk(ch, 'del')
                elif t in (W + 'hyperlink', W + 'smartTag', W + 'sdt', W + 'sdtContent', W + 'fldSimple'):
                    walk(ch, modo)
        walk(p, 'norm')
        return ''.join(ac).strip(), ''.join(mk).strip()

    def corpo(self, body):
        A, M = [], []
        for el in body:
            if el.tag == W + 'p':
                a, m = self.par(el)
                if a or m:
                    A.append(a); M.append(m)
            elif el.tag == W + 'tbl':
                for tr in el.iter(W + 'tr'):
                    ca, cm = [], []
                    for tc in tr.findall(W + 'tc'):
                        pa, pm = [], []
                        for p in tc.iter(W + 'p'):
                            a, m = self.par(p)
                            if a: pa.append(a)
                            if m: pm.append(m)
                        ca.append(' ¶ '.join(pa)); cm.append(' ¶ '.join(pm))
                    A.append('| ' + ' | '.join(ca) + ' |'); M.append('| ' + ' | '.join(cm) + ' |')
            elif el.tag == W + 'sdt':
                c = el.find(W + 'sdtContent')
                if c is not None:
                    a, m = self.corpo(c)
                    A += a; M += m
        return A, M


DOCUMENTOS = pathlib.Path(__file__).resolve().parents[1] / 'documentos'
arq, pref = sys.argv[1], sys.argv[2]
if not pathlib.Path(arq).exists() and (DOCUMENTOS / arq).exists():
    arq = str(DOCUMENTOS / arq)
z = zipfile.ZipFile(arq)
doc = ET.fromstring(z.read('word/document.xml'))
L = Leitor()
A, M = L.corpo(doc.find(W + 'body'))
open(pref + '.aceito.txt', 'w', encoding='utf-8').write('\n'.join(A) + '\n')
open(pref + '.marcado.txt', 'w', encoding='utf-8').write('\n'.join(M) + '\n')
com = []
if 'word/comments.xml' in z.namelist():
    cx = ET.fromstring(z.read('word/comments.xml'))
    for c in cx.findall(W + 'comment'):
        i = c.get(W + 'id')
        txt = ' / '.join(''.join(t.text or '' for t in p.iter(W + 't')) for p in c.iter(W + 'p')).strip()
        com.append(f'[C{i}] ({c.get(W + "author")}) sobre «{L.ancoras.get(i, "?")[:160]}»\n      {txt}')
open(pref + '.comentarios.txt', 'w', encoding='utf-8').write('\n'.join(com) + '\n')
print(arq, '->', len(A), 'linhas,', len(com), 'comentários')
