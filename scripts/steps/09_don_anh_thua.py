# Bỏ ảnh WordPress cũ không còn trang nào dùng khỏi bản xuất bản (ảnh gốc vẫn giữ trong content/wp-content)
_USED = set()
_UPL = re.compile(r'wp-content/uploads/[^"\'<>)?#\\]+?\.(?:jpe?g|png|gif|webp|svg|bmp)', re.I)
_nfc = lambda t: _ud.normalize('NFC', urllib.parse.unquote(html.unescape(t)))
for _root, _dirs, _files in os.walk(OUT):
    for _f in _files:
        if _f.endswith(('.html', '.css', '.js', '.json', '.xml', '.svg')):
            _USED.update(_nfc(x) for x in _UPL.findall(open(os.path.join(_root, _f), encoding='utf-8', errors='ignore').read()))
_nd = _sz = 0
for _root, _dirs, _files in os.walk(os.path.join(OUT, 'wp-content')):
    for _f in _files:
        _p = os.path.join(_root, _f)
        if not re.search(r'\.(jpe?g|png|gif|webp|svg|bmp)$', _f, re.I): continue  # PDF, tài liệu: luôn giữ
        if _nfc(os.path.relpath(_p, OUT).replace(os.sep, '/')) not in _USED:
            _sz += os.path.getsize(_p); _nd += 1; os.remove(_p)
print(f'bỏ {_nd} ảnh cũ không dùng, {_sz / 1e6:.0f} MB')
