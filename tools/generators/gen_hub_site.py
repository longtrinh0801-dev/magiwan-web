"""Trang 'Giải pháp theo loại phương tiện' trên site: lấy nội dung trang tổng hợp (out/index.html),
gói CSS trong phạm vi .nd319 để không ảnh hưởng header/footer của site, trỏ thẻ xe sang bài trên site."""
import os, re, json, shutil
from bs4 import BeautifulSoup
from gen_site import MAP, HUB, GEN
from data import V

OUT = 'out'; DST = os.path.join('site_pages', HUB)
SC = '.nd319'


def split_rules(css):
    i, n, out = 0, len(css), []
    while i < n:
        j = css.find('{', i)
        if j < 0: break
        sel = css[i:j].strip(); depth = 1; k = j + 1
        while k < n and depth:
            depth += {'{': 1, '}': -1}.get(css[k], 0); k += 1
        out.append((sel, css[j + 1:k - 1])); i = k
    return out


def scope(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    res = []
    for sel, body in split_rules(css):
        if sel.startswith('@media') or sel.startswith('@supports'):
            res.append(f'{sel}{{{scope(body)}}}')
        elif sel.startswith('@'):
            res.append(f'{sel}{{{body}}}')
        else:
            parts = []
            for s in sel.split(','):
                s = s.strip()
                if s in (':root', 'html', 'body', '*'): parts.append(SC if s != '*' else f'{SC} *')
                elif s.startswith(('html ', 'body ')): parts.append(SC + ' ' + s.split(' ', 1)[1])
                else: parts.append(f'{SC} {s}')
            res.append(','.join(parts) + '{' + body + '}')
    return '\n'.join(res)


def build(lang='vi'):
    EN = lang == 'en'
    if not EN: shutil.rmtree(DST, ignore_errors=True); os.makedirs(os.path.join(DST, 'img'))
    soup = BeautifulSoup(open(os.path.join(OUT, 'index_en.html' if EN else 'index.html')).read(), 'lxml')
    css = scope(soup.find('style').string)
    main = soup.find('main')
    chip = main.find(class_='chip')
    if chip: chip.string = 'Decree No. 319/2026/ND-CP' if EN else 'Nghị định 319/2026/NĐ-CP'
    new2site = {V[k]['slug']: m['old'] for k, m in MAP.items()}
    for a in main.find_all('a'):
        mm = re.match(r'^([^/]+)/trang_bai_viet(?:_en)?\.html$', a.get('href', ''))
        if mm: a['href'] = '{{R}}' + new2site[mm.group(1)] + '/'
    for img in main.find_all('img'):
        src = img['src']
        if src.startswith('data:'): continue
        p = os.path.join(OUT, src); b = os.path.basename(p)
        shutil.copy(p, os.path.join(DST, 'img', b)); img['src'] = '{{R}}' + HUB + '/img/' + b
        img.attrs.pop('onerror', None)
    inner = main.decode_contents()
    body = (f'<style>{css}\n{SC}{{background:transparent;padding:8px 0 80px}}{SC} .intro{{padding-top:48px}}</style>'
            f'<div class="nd319"><div class="wrap">{inner}'
            + (f'<p style="margin-top:34px;font-size:15px">Overview of the requirements and the solution: <a href="{{{{R}}}}{GEN}/">Vehicle management solution compliant with Decree No. 319/2026/ND-CP</a>.</p></div></div>' if EN else
               f'<p style="margin-top:34px;font-size:15px">Tổng quan yêu cầu và giải pháp: <a href="{{{{R}}}}{GEN}/">Giải pháp quản lý phương tiện đáp ứng Nghị định 319/2026/NĐ-CP</a>.</p></div></div>'))
    open(os.path.join(DST, 'body_en.html' if EN else 'body.html'), 'w').write(body)
    if EN:
        pj = os.path.join(DST, 'page.json'); m = json.load(open(pj))
        m.update({'title_en': 'Solutions by vehicle type – Decree 319/2026', 'desc_en': 'Choose your vehicle type to see the mandatory deadlines, the equipment to install and how AI raises alerts under Decree No. 319/2026/ND-CP.'})
        json.dump(m, open(pj, 'w'), ensure_ascii=False, indent=1); return
    json.dump({'slug': HUB, 'title': 'Giải pháp theo loại phương tiện – Nghị định 319/2026', 'active': 'Giải pháp',
               'desc': 'Chọn loại xe để xem mốc bắt buộc, thiết bị cần lắp và cách AI cảnh báo theo Nghị định 319/2026/NĐ-CP.',
               'og': 'img/magiwan_k29_render.jpg'}, open(os.path.join(DST, 'page.json'), 'w'), ensure_ascii=False, indent=1)
    print(os.listdir(os.path.join(DST, 'img')))


if __name__ == '__main__':
    build(); build('en')
