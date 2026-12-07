import json, os
import data, gen_site
from gen_dashcam import SLUG, TITLE, EXC
MD = 'thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319'
data.V['dash'] = dict(slug=SLUG, excerpt=EXC)
gen_site.NEW2OLD[MD] = MD
gen_site.MAP['dash'] = dict(old=SLUG, id=9000006, title=TITLE, featured='hero_dashcam.jpg',
    title_en='Dashcam journey monitoring device with integrated AI cameras (DMS, ADAS) under Decree No. 319/2026/ND-CP',
    excerpt_en='A windshield-mounted AI Dashcam combines journey monitoring, a DMS camera and an ADAS camera in one device, with 2 extra camera channels. For trucks, tractor units, taxis and vehicles under 16 seats.')
gen_site.build('dash'); gen_site.build('dash', 'en')
pj = os.path.join(gen_site.DST, SLUG, 'post.json'); m = json.load(open(pj))
import shutil; shutil.copy(os.path.join('out', SLUG, 'img', 'thumb_dashcam.jpg'), os.path.join(gen_site.DST, SLUG, 'img', 'thumb_dashcam.jpg'))
m.update(featured='img/thumb_dashcam.jpg', categories=[336], date='2026-12-07T13:00:00')
json.dump(m, open(pj, 'w'), ensure_ascii=False, indent=1); print(m['title'])
