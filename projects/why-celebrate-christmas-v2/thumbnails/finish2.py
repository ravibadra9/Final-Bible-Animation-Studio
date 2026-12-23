from PIL import Image; from pathlib import Path
H=Path(__file__).parent; F=sorted((H/"round2").glob("*.png")); T=Image.new("RGB",(1530,1000),"white")
for i,f in enumerate(F):
    im=Image.open(f).convert("RGB"); w,h=im.size; nh=min(h,round(w*9/16)); t=(h-nh)//2; im=im.crop((0,t,w,t+nh)).resize((1280,720),Image.LANCZOS); im.save(H/f"round2/{f.stem}.jpg",quality=91); T.paste(im.resize((500,281)),((i%3)*510,(i//3)*300)); T.paste(im.resize((168,94)),(i*180,620))
T.save(H.parent/"build/new_thumbs2.jpg",quality=92)
