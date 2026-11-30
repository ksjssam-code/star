"""CDS hips2fits에서 천체 사진을 받아 img/sky/ 에 저장 (GitHub Actions에서 실행)"""
import urllib.request, urllib.parse, os, time
OUT='img/sky';os.makedirs(OUT,exist_ok=True)
B='https://alasky.cds.unistra.fr/hips-image-services/hips2fits?'
D='CDS/P/DSS2/color';M='CDS/P/Mellinger/color';T='CDS/P/2MASS/color'
J=[]
# 관측 퀘스트 13개 천체 (정사각형)
for k,ra,de,fov,h in [('m44',130.10,19.67,1.4,D),('m45',56.75,24.12,2.0,D),('n4755',193.40,-60.37,0.35,D),('m13',250.42,36.46,0.35,D),('n5139',201.70,-47.48,0.8,D),('n104',6.02,-72.08,0.7,D),
  ('m42',83.82,-5.39,0.9,D),('n2237',97.98,4.94,1.7,D),('n6888',303.03,38.35,0.5,D),('n7023',315.40,68.17,0.45,D),('n1973',83.80,-4.78,0.4,D),('b33',85.25,-2.46,0.35,D),('coal',192.7,-62.5,10,M)]:
    J.append((k,dict(hips=h,width=600,height=600,fov=fov,ra=ra,dec=de)))
# 오리온 대성운 확대 (사다리꼴 성단 중심)
K='CDS/P/2MASS/K';KX={'stretch':'asinh','min_cut':'0.5%','max_cut':'99.9%'}
for i,(fov,h) in enumerate([(14,M),(3.2,D),(1.0,D),(0.3,K),(0.1,K),(0.035,K)]):
    J.append((f'orion{i}',dict(hips=h,width=1400,height=940,fov=fov,ra=83.81840,dec=-5.38753,**(KX if h==K else {}))))
bad=[]
for name,p in J:
    p.update(projection='TAN',coordsys='icrs',format='jpg')
    url=B+urllib.parse.urlencode(p);fn=f'{OUT}/{name}.jpg'
    for a in range(4):
        try:
            with urllib.request.urlopen(url,timeout=180) as r:data=r.read()
            if data[:2]!=b'\xff\xd8':raise ValueError('not jpg: '+data[:200].decode('utf8','ignore'))
            open(fn,'wb').write(data);print('ok',name,len(data));break
        except Exception as e:
            print('retry',name,e);time.sleep(5)
    else: bad.append(name)
print('FAILED',bad)
