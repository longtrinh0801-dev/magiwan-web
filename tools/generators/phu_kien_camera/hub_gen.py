# -*- coding: utf-8 -*-
"""Trang hub chuyên mục Phụ kiện camera, cùng định dạng trang Giải pháp theo loại phương tiện."""
import json, os, re, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/outputs/repo'
SRC = '/mnt/user-data/uploads/ADA Web/magiwan-web-github/content/pages/giai-phap-theo-loai-phuong-tien/body.html'
SHARED = 'side-view-camera-a1wz4-series'
hub = open(SRC).read()
css = hub[:hub.index('</style>') + 8]
css = css.replace('</style>', '.nd319 .vc .ph img{object-fit:contain;background:#fff;padding:14px}.nd319 .grp{margin-top:44px}.nd319 .grp h2 img{width:44px;height:44px}'
                  '.nd319 .grp .sub{margin-left:58px}.nd319 .intro .kt .v{font-size:22px}.nd319 .vc .tt img{width:38px;height:38px;flex:none}</style>')
items = json.load(open(os.path.join(OUT, 'hub_items.json')))
GROUPS = [('side', ('Camera bên hông', 'Side cameras'), ('Quan sát điểm mù dọc thân xe khi rẽ, chuyển làn, vào bến.', 'Watch the blind spot along the body when turning, changing lanes or docking.'), 'eye'),
          ('rear', ('Camera lùi, camera trước', 'Rear and front-view cameras'), ('Thấy vùng khuất sau đuôi và sát đầu xe khi lùi, vào kho.', 'See the hidden zones behind the tail and in front of the bumper.'), 'cam'),
          ('cab', ('Camera trong cabin', 'In-cab cameras'), ('Ghi mặt đường phía trước và hành vi trong cabin.', 'Record the road ahead and what happens in the cab.'), 'dual'),
          ('dome', ('Camera dome trong khoang', 'In-cabin dome cameras'), ('Gắn trần khoang khách, cabin, khoang hàng.', 'Ceiling mount for passenger areas, cabs and cargo boxes.'), 'video'),
          ('haz', ('Xe chở hàng nguy hiểm', 'Hazardous-goods vehicles'), ('Camera vỏ kim loại cho xe bồn xăng dầu, hoá chất.', 'Metal-housed cameras for fuel and chemical tankers.'), 'fire'),
          ('mon', ('Màn hình', 'Monitors'), ('Màn hình LCD cho tài xế xem camera.', 'LCD monitors for the driver to view the cameras.'), 'monitor')]


def body(lang):
    i = 0 if lang == 'vi' else 1
    ico = lambda k, s: f'<img src="{{{{R}}}}{SHARED}/img/ic_{k}.svg" alt="" width="{s}" height="{s}">'
    h = [css, '<div class="nd319"><div class="wrap">',
         '<div class="intro"><div><span class="chip">' + ('Phụ kiện camera' if i == 0 else 'Camera accessories') + '</span>',
         '<h1>' + ('Camera, màn hình cho mọi vị trí trên xe' if i == 0 else 'Cameras and monitors for every spot on the vehicle') + '</h1>',
         '<p>' + ('Camera AHD và màn hình dùng cùng đầu ghi MDVR, camera hành trình 4G của Magiwan. Chọn theo vị trí cần quan sát: hai bên hông, đuôi xe, kính lái, trong khoang, hoặc xe chở hàng nguy hiểm.' if i == 0 else
                  'AHD cameras and monitors that work with Magiwan MDVRs and 4G dashcams. Choose by the area you need to see: the sides, the tail, the windscreen, the cabin, or hazardous-goods vehicles.') + '</p></div>',
         '<div class="tiles" style="grid-template-columns:1fr 1fr;margin:0">',
         f'<div class="kt"><div class="kh">{ico("hd", 28)}' + ('Độ phân giải' if i == 0 else 'Resolution') + '</div><div class="v">720p – 1080p</div></div>',
         f'<div class="kt c3"><div class="kh">{ico("drop", 28)}' + ('Lắp ngoài xe' if i == 0 else 'Exterior models') + '</div><div class="v">IP68</div></div></div></div>']
    for g, gt, gd, gi in GROUPS:
        its = [x for x in items if x[6] == g]
        if not its: continue
        h.append(f'<div class="grp"><h2>{ico(gi, 44)}{gt[i]}</h2><p class="sub">{gd[i]}</p><div class="grid6">')
        for code, sl, nvi, nen, dsc, pimg, _ in its:
            nm = nvi if i == 0 else nen
            h.append(f'<article class="vc"><a class="ph" href="{{{{R}}}}{sl}/"><img alt="{nm}" loading="lazy" src="{{{{R}}}}{sl}/img/{pimg}"/></a>'
                     f'<div class="bd"><div class="tt">{ico(gi, 38)}<div><h3><a href="{{{{R}}}}{sl}/">{nm}</a></h3><p>{dsc[i]}</p></div></div></div></article>')
        h.append('</div></div>')
    h.append('<div class="note" style="margin-top:44px">' + ico('bolt', 30) + '<div>' + ('Cần tư vấn cấu hình camera cho đội xe? Gọi hotline <a href="tel:19006061">1900 6061</a> để kỹ thuật viên Magiwan khảo sát và đề xuất.' if i == 0 else
             'Need advice on a camera setup for your fleet? Call <a href="tel:19006061">1900 6061</a> and a Magiwan technician will survey your vehicles.') + '</div></div>')
    h.append('</div></div>')
    return '\n'.join(h)


d = os.path.join(OUT, 'content', 'pages', 'phu-kien-camera'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'body.html'), 'w').write(body('vi'))
open(os.path.join(d, 'body_en.html'), 'w').write(body('en'))
json.dump({'slug': 'danh-muc/dich-vu/san-pham/phu-kien-camera', 'title': 'Phụ kiện camera', 'active': 'Sản phẩm',
           'desc': 'Camera bên hông, camera lùi, camera trong cabin, camera dome, camera cho xe bồn và màn hình LCD dùng cùng đầu ghi MDVR của Magiwan.',
           'title_en': 'Camera accessories',
           'desc_en': 'Side, rear, in-cab, dome and tanker cameras plus LCD monitors that work with Magiwan MDVRs.'},
          open(os.path.join(d, 'page.json'), 'w'), ensure_ascii=False, indent=1)
print('hub ok')
