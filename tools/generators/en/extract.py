"""Tách đơn vị dịch (khối HTML nội dòng, thuộc tính, chuỗi JS, chữ SVG) từ các trang ND319 -> en/units.json"""
import re, os, json, sys
sys.path.insert(0, '/home/claude/nd319')
from bs4 import BeautifulSoup, NavigableString, Comment, Tag
from data import V

VI = re.compile('[ăâđêôơưáàảãạấầẩẫậắằẳẵặéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]', re.I)
INLINE = {'a', 'strong', 'b', 'em', 'i', 'span', 'br', 'small', 'sup', 'sub', 'code', 'time', 'u', 'mark', 'abbr'}
PAGES = {'hub': 'out/index.html', 'gen_tt': 'en/gen_tuongtac.html', 'gen_ct': 'en/gen_content.html'}
for k in V: PAGES[k] = f'out/{V[k]["slug"]}/trang_bai_viet.html'
norm = lambda s: ' '.join(s.split())


def all_inline(e):
    return all((not isinstance(d, Tag)) or d.name in INLINE for d in e.descendants)


def units_of(root):
    out = []
    def rec(e):
        for c in list(e.children):
            if isinstance(c, Comment): continue
            if isinstance(c, NavigableString):
                if VI.search(c) and not all_inline(e):
                    out.append(('text', c))
                continue
            if c.name in ('script', 'style', 'svg'): continue
            if VI.search(c.get_text()) and all_inline(c) and (c.name not in INLINE or not all_inline(e)):
                out.append(('el', c))
            else:
                rec(c)
    rec(root)
    return out


def inner(e): return norm(e.decode_contents())


if __name__ == '__main__':
    U = {}
    def add(s, kind):
        if s and VI.search(s): U.setdefault(s, kind)
    for k, p in PAGES.items():
        b = BeautifulSoup(open(p).read(), 'lxml')
        for kind, e in units_of(b.html):
            add(norm(str(e)) if kind == 'text' else inner(e), 'html')
        for t in b.find_all(True):
            for a in ('alt', 'title', 'aria-label', 'content', 'placeholder'):
                v = t.get(a)
                if isinstance(v, str): add(norm(v), 'attr')
        for s in b('script'):
            for m in re.findall(r"'((?:[^'\\]|\\.)*)'", s.string or ''):
                add(m, 'js')
    svgs = set()
    for d in os.listdir('site_posts'):
        for f in os.listdir(f'site_posts/{d}/img'):
            if f.endswith('.svg'): svgs.add(f'site_posts/{d}/img/{f}')
    for f in sorted(svgs):
        for m in re.findall(r'<text[^>]*>(.*?)</text>', open(f).read(), re.S):
            for t in re.findall(r'>([^<]+)<', '>' + m + '<'):
                add(norm(t), 'svg')
    items = sorted(U.items(), key=lambda kv: (kv[1], kv[0]))
    json.dump([[i, s, k] for i, (s, k) in enumerate(items)], open('en/units.json', 'w'), ensure_ascii=False, indent=0)
    print(len(items), sum(len(s) for s, _ in items), {k: sum(1 for _, x in items if x == k) for k in ('html', 'attr', 'js', 'svg')})
