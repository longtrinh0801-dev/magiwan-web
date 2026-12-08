from rembg import remove, new_session
from PIL import Image
s=new_session('isnet-general-use')
for f,n in [('2bf4f684','reefer'),('e103e258','coach'),('f005f8da','tractor'),('6c870cef','taxi')]:
    im=Image.open(f'/mnt/user-data/uploads/{f}-image.png').convert('RGB')
    o=remove(im,session=s); o.save(f'img/{n}_raw.png')
    bg=Image.new('RGB',o.size,(200,200,200)); bg.paste(o,mask=o.split()[3]); bg.save(f'/tmp/{n}_chk.jpg')
    print(n,o.getbbox())
