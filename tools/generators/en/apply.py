"""Áp từ điển VI->EN (en/dict.json) lên trang HTML/SVG đã sinh."""
import re, json, os, sys, html as _h
sys.path.insert(0, '/home/claude/nd319'); sys.path.insert(0, '/home/claude/nd319/en')
from bs4 import BeautifulSoup, NavigableString, Comment
from extract import units_of, inner, norm, VI

D = json.load(open('/home/claude/nd319/en/dict.json'))
MISS = set()
EXTRA = {'4 · Camera khoang sau': '4 · Rear cabin camera', '· Camera khoang 1 ·': '· Cabin camera 1 ·'}


def tr(s):
    k = norm(s)
    if k in D: return D[k]
    if VI.search(k): MISS.add(k)
    return None


def html_en(src_html, svg_map=None, link_map=None):
    b = BeautifulSoup(src_html, 'lxml')
    if b.html: b.html['lang'] = 'en'
    for kind, e in units_of(b.html):
        if kind == 'text':
            t = tr(str(e))
            if t is not None: e.replace_with(NavigableString(' ' + t + ' ' if str(e).strip() != str(e) else t))
        else:
            t = tr(inner(e))
            if t is not None:
                e.clear(); e.append(BeautifulSoup(t, 'html.parser'))
    for t in b.find_all(True):
        for a in ('alt', 'title', 'aria-label', 'content', 'placeholder'):
            v = t.get(a)
            if isinstance(v, str) and VI.search(v):
                x = tr(v)
                if x is not None: t[a] = x
    for s in b('script'):
        if s.string and VI.search(s.string):
            def rep(m):
                x = D.get(m.group(1))
                if x is None:
                    if VI.search(m.group(1)): MISS.add(m.group(1))
                    return m.group(0)
                return "'" + x.replace("\\", "\\\\").replace("'", "\\'") + "'"
            s.string = re.sub(r"'((?:[^'\\]|\\.)*)'", rep, s.string)
    out = str(b)
    for a, c in EXTRA.items(): out = out.replace(a, c)
    if svg_map:
        for a, c in svg_map.items(): out = out.replace(a, c)
    if link_map:
        for a, c in link_map.items(): out = out.replace(a, c)
    return out


def svg_en(src):
    s = open(src).read()
    def rep_text(m):
        body = m.group(2)
        body = re.sub(r'>([^<]+)<', lambda mm: '>' + (_h.escape(D[norm(mm.group(1))], quote=False) if VI.search(mm.group(1)) and norm(mm.group(1)) in D else mm.group(1)) + '<', '>' + body + '<')[1:-1]
        for t in re.findall(r'>([^<]+)<', '>' + body + '<'):
            if VI.search(t): MISS.add(norm(t))
        return m.group(1) + body + m.group(3)
    s = re.sub(r'(<text[^>]*>)(.*?)(</text>)', rep_text, s, flags=re.S)
    s = s.replace('lang="vi"', 'lang="en"')
    return s
