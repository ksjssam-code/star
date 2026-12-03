import urllib.request, urllib.parse, json, os, time
OUT='img/l6';os.makedirs(OUT,exist_ok=True)
UA={'User-Agent':'starlab-edu/1.0 (classroom; github ksjssam-code/star)'}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60) as r:return r.read()
log={}
for k,wiki,title in [('uribyol','ko','우리별 1호'),('uribyol2','en','KITSAT-1'),('lander','ko','한국형 달 탐사'),('naroc','ko','나로우주센터'),('kplo2','en','Danuri')]:
  try:
    api=f'https://{wiki}.wikipedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','format':'json','titles':title,'prop':'pageimages|pageprops','piprop':'thumbnail|name','pithumbsize':1000,'redirects':1})
    d=json.loads(get(api));p=list(d['query']['pages'].values())[0]
    t=p.get('thumbnail',{}).get('source');log[k]={'name':p.get('pageimage'),'src':t}
    if t:time.sleep(1);open(f'{OUT}/cand_{k}.jpg','wb').write(get(t))
    if p.get('pageimage'):
      api2='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','format':'json','titles':'File:'+p['pageimage'],'prop':'imageinfo','iiprop':'extmetadata'})
      m=list(json.loads(get(api2))['query']['pages'].values())[0].get('imageinfo',[{}])[0].get('extmetadata',{})
      log[k]['license']=m.get('LicenseShortName',{}).get('value');log[k]['artist']=m.get('Artist',{}).get('value','')[:120]
  except Exception as e: log[k]={'err':str(e)[:150]}
  time.sleep(1.5)
open(f'{OUT}/log4.json','w').write(json.dumps(log,ensure_ascii=False,indent=1))
