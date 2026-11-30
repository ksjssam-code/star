import urllib.request, urllib.parse, os
OUT='img/sky/test';os.makedirs(OUT,exist_ok=True)
B='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'
RA,DE=83.81840,-5.38753
V=[]
for fov in [1.0,0.3,0.1,0.035]:
  for tag,h,ex in [('hst','CDS/P/HST/EPO',{}),('k','CDS/P/2MASS/K',{'stretch':'asinh','min_cut':'0.5%','max_cut':'99.9%'}),
                   ('k2','CDS/P/2MASS/K',{'stretch':'log'}),('red','CDS/P/DSS2/red',{'stretch':'asinh','min_cut':'1%','max_cut':'99.95%'}),
                   ('ps','CDS/P/PanSTARRS/DR1/color-z-zg-g',{}),('spz','CDS/P/SPITZER/color',{})]:
    V.append((f'{tag}_{fov}',dict(hips=h,width=700,height=470,fov=fov,ra=RA,dec=DE,**ex)))
for name,p in V:
  p.update(projection='TAN',coordsys='icrs',format='jpg')
  try:
    with urllib.request.urlopen(B+urllib.parse.urlencode(p),timeout=120) as r:d=r.read()
    if d[:2]!=b'\xff\xd8':raise ValueError(d[:150])
    open(f'{OUT}/{name}.jpg','wb').write(d);print('ok',name,len(d))
  except Exception as e:print('FAIL',name,str(e)[:200])
