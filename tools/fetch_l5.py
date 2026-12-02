import urllib.request, os, json
OUT='img/l5/hi';os.makedirs(OUT,exist_ok=True)
C={
 'glimpse_spec':['https://assets.science.nasa.gov/content/dam/science/missions/webb/science/2026/06/STScI-01KTM7Y7M8E1TVXP5KDNQMWRNV.jpg/jcr:content/renditions/2000x1279.jpg'],
 'glimpse_img':['https://assets.science.nasa.gov/content/dam/science/missions/webb/science/2026/06/STScI-01KTM4PHQTQEBK0TWEFSNGHHMC.png/jcr:content/renditions/2000x2000.jpg'],
 'hubble':['https://commons.wikimedia.org/wiki/Special:FilePath/HST-SM4.jpeg?width=1400','https://commons.wikimedia.org/wiki/Special:FilePath/Hubble_Space_Telescope_(27946391011).jpg?width=1400'],
 'jwst':['https://commons.wikimedia.org/wiki/Special:FilePath/JWST_spacecraft_model_2.png?width=1600','https://commons.wikimedia.org/wiki/Special:FilePath/James_Webb_Space_Telescope_2009_top.jpg?width=1600','https://commons.wikimedia.org/wiki/Special:FilePath/JWST_spacecraft_model_3.png?width=1600'],
 'hudf':['https://commons.wikimedia.org/wiki/Special:FilePath/Hubble_ultra_deep_field.jpg?width=1600','https://commons.wikimedia.org/wiki/Special:FilePath/Hubble_ultra_deep_field_high_rez_edit1.jpg?width=1600'],
 'webbdeep':['https://commons.wikimedia.org/wiki/Special:FilePath/Webb\'s_First_Deep_Field.jpg?width=1600','https://commons.wikimedia.org/wiki/Special:FilePath/Webb%27s_First_Deep_Field_(weic2209a).jpg?width=1600','https://commons.wikimedia.org/wiki/Special:FilePath/SMACS_0723_Webb_First_Deep_Field.jpg?width=1600'],
}
log={}
for k,urls in C.items():
  log[k]=[]
  for u in urls:
    try:
      req=urllib.request.Request(u,headers={'User-Agent':'starlab-edu/1.0 (classroom; github ksjssam-code/star)'})
      with urllib.request.urlopen(req,timeout=120) as r:d=r.read();ct=r.headers.get('content-type','')
      if len(d)<5000 or 'image' not in ct: raise ValueError(ct+' '+str(len(d)))
      ext='png' if 'png' in ct else 'jpg'
      open(f'{OUT}/{k}.{ext}','wb').write(d);log[k].append(['ok',u,len(d)]);break
    except Exception as e: log[k].append(['fail',u,str(e)[:120]])
open(f'{OUT}/log.json','w').write(json.dumps(log,ensure_ascii=False,indent=1));print(log)
