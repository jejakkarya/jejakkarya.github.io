#!/bin/bash
# shot.sh name t1 t2 ... -> ks_name.jpg
n=$1; shift
PAGE=$n.html python3 rec.py frames "$@" && python3 -c "
import sys;from PIL import Image;ts=sys.argv[1:];ims=[Image.open(f'k_{float(t)}.jpg').resize((270,480)) for t in ts];c=4;r=(len(ims)+3)//4;o=Image.new('RGB',(270*c,480*r),'white');[o.paste(im,((i%c)*270,(i//c)*480)) for i,im in enumerate(ims)];o.save('ks_$n.jpg')" "$@"
