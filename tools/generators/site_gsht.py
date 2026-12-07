import json, os
import data, gen_site
from gen_gsht import SLUG, TITLE, EXC
data.V['gsht'] = dict(slug=SLUG, excerpt=EXC)
gen_site.MAP['gsht'] = dict(old=SLUG, id=9000005, title=TITLE, featured='hero_mdvr.jpg',
    title_en='MDVR journey monitoring device with integrated AI cameras (DMS, ADAS, BSD) under Decree No. 319/2026/ND-CP',
    excerpt_en='One AI recorder combines journey monitoring, the driver camera, the passenger cabin camera and in-vehicle alerts. What Decree No. 319/2026/ND-CP requires, connections, storage, specifications and configurations by vehicle type.')
gen_site.build('gsht'); gen_site.build('gsht', 'en')
pj = os.path.join(gen_site.DST, SLUG, 'post.json'); m = json.load(open(pj))
import shutil; shutil.copy(os.path.join('out', SLUG, 'img', 'thumb_mdvr.jpg'), os.path.join(gen_site.DST, SLUG, 'img', 'thumb_mdvr.jpg'))
m.update(featured='img/thumb_mdvr.jpg', categories=[336], date='2026-12-07T10:00:00')
json.dump(m, open(pj, 'w'), ensure_ascii=False, indent=1)
print(m)
