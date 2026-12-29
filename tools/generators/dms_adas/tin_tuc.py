# -*- coding: utf-8 -*-
"""Tin tuc: thay hinh xe tai bieu tuong bang anh that (ADAS) va anh tai xe AI (DMS). python3 tin.py <content/posts>"""
import sys,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from dms_adas import *
P=sys.argv[1]
for V,e in((1,''),(0,'-en')):
    L=lambda a,b:a if V else b
    f=f'{P}/tai-nan-giam-boi-thuong-tang-video-hanh-trinh-bao-ve-chu-xe/img/hoat-anh-clip-bang-chung{e}.svg';t=strip(open(f,encoding='utf-8').read())
    a=t.index('<g class="drv">');b=t.index('<text x="184" y="390"')
    bx=(440,0,1173,501);x,y,w,h=48,164,272,186;k=w/733
    cr=L('Ảnh: ','Photo: ')+'David McKelvey, CC BY 2.0 '+L('(đã cắt, làm mờ)','(cropped, blurred)')
    g=f'<style>.shift{{animation:sf .8s steps(1) infinite}}@keyframes sf{{50%{{opacity:.35}}}}.rec{{animation:rc 1s steps(2) infinite}}@keyframes rc{{50%{{opacity:.15}}}}</style><clipPath id="pnA"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath><g clip-path="url(#pnA)"><image href="{img("xe_truoc",bx,560)}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/><g transform="translate({x-440*k:.2f} {y}) scale({k:.4f})"><path d="M785 436H1070L1130 501H710z" fill="#E0361F" opacity=".55" class="shift"/>{br(576,230,714,372,"#4BD08E",7)}{br(764,68,1090,446,"#FF5A3D",10)}</g>{tag(x+8,y+8,"Camera ADAS",112,10.5)}</g>'
    t=t[:a]+g+t[b:].replace('<text x="184" y="390"','<text x="184" y="378"',1).replace('</text>','</text>'+T(184,397,cr,8.5,GR,500,'middle'),1)
    open(f,'w',encoding='utf-8').write(t)
    f=f'{P}/trung-tam-du-lieu-ai-60-mw-ai-tren-xe-chay-o-dau/img/hoat-anh-edge-cloud{e}.svg';t=strip(open(f,encoding='utf-8').read())
    a=t.index('<g transform="translate(50 40) scale(1.05)">');b=t.index('<text x="30" y="210"');bx=(330,120,885,425)
    g=f'<clipPath id="pnB"><rect x="14" y="14" width="302" height="166" rx="12"/></clipPath><g clip-path="url(#pnB)">{cell("ngu",14,14,302,166,bx,beams(MY,430,150)+mesh(MY,1.6)+br(*FACE,"#FF3B30",6))}{tag(22,22,"Camera DMS",108,10.5)}<rect x="{312-len(AI[1-V])*4.9:.0f}" y="163" width="{len(AI[1-V])*4.9:.0f}" height="14" rx="4" fill="#0B1722" fill-opacity=".62"/>{T(308,173,AI[1-V],8.5,"#fff",500,"end")}</g>'
    t=t[:a]+g+t[b:];t=t.replace('</style>','.rec{animation:rc 1s steps(2) infinite}@keyframes rc{50%{opacity:.15}}.beam{animation:bm 1.6s ease-in-out infinite alternate}@keyframes bm{from{opacity:.35}to{opacity:1}}\n</style>',1)
    open(f,'w',encoding='utf-8').write(t)
