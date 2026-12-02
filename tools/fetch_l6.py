import urllib.request, urllib.parse, json, os, re
OUT='img/l6';os.makedirs(OUT,exist_ok=True)
UA={'User-Agent':'starlab-edu/1.0 (classroom; github ksjssam-code/star)'}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60) as r:return r.read()
Q={'uribyol':['우리별 1호','우리별1호 인공위성','KITSAT-1 OSCAR 23'],'fallen':['Fallen Astronaut AS15-88-11894','Fallen Astronaut plaque Moon'],'golden':['Voyager Golden Record cover','Voyager Golden Record']}
import time
log={}
for k,qs in Q.items():
  log[k]=[]
  for q in qs:
    try:
      api='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','format':'json','generator':'search','gsrnamespace':6,'gsrsearch':q+' filetype:bitmap','gsrlimit':5,'prop':'imageinfo','iiprop':'url|extmetadata|mime','iiurlwidth':1000})
      d=json.loads(get(api));pages=sorted(d.get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',99))
      got=False
      for p in pages:
        ii=p['imageinfo'][0];
        if 'image' not in ii.get('mime',''):continue
        m=ii.get('extmetadata',{});lic=m.get('LicenseShortName',{}).get('value','');art=re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:80]
        time.sleep(1.5);data=get(ii['thumburl']);n=len(log[k]);open(f'{OUT}/cand_{k}_{n}.jpg','wb').write(data)
        log[k].append({'n':n,'q':q,'file':p['title'],'license':lic,'artist':art,'size':len(data)})
      time.sleep(2)
      log[k].append({'q':q,'none':True})
    except Exception as e: log[k].append({'q':q,'err':str(e)[:150]})
open(f'{OUT}/log3.json','w').write(json.dumps(log,ensure_ascii=False,indent=1))
