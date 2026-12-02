import urllib.request, urllib.parse, json, os, re
OUT='img/l6';os.makedirs(OUT,exist_ok=True)
UA={'User-Agent':'starlab-edu/1.0 (classroom; github ksjssam-code/star)'}
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60) as r:return r.read()
Q={'sputnik':['Sputnik 1 replica','Sputnik asm'],'apollo11':['Apollo 11 Lunar Module Eagle lunar orbit','Apollo 11 lunar module'],
 'mariner10':['Mariner 10 spacecraft','Mariner 10'],'viking1':['Viking 1 lander first image Mars surface','Viking lander model'],
 'voyager1':['Voyager spacecraft','Voyager 1 spacecraft'],'uribyol':['KITSAT-1 satellite','Uribyol 1'],'cassini':['Cassini Saturn orbit insertion','Cassini spacecraft'],
 'iss':['International Space Station after undocking STS-132','International Space Station'],'naro':['Naro-1 rocket launch','Naro space launch vehicle'],
 'philae':['Philae lander comet 67P','Philae lander'],'newhorizons':['Pluto New Horizons color image','New Horizons spacecraft'],
 'perseverance':['Perseverance rover selfie Mars','Perseverance rover'],'nuri':['Nuri rocket launch','Nuri KSLV-II'],'danuri':['Danuri lunar orbiter','Korea Pathfinder Lunar Orbiter']}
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
        data=get(ii['thumburl']);open(f'{OUT}/{k}.jpg','wb').write(data)
        log[k].append({'q':q,'file':p['title'],'license':lic,'artist':art,'size':len(data)});got=True;break
      if got:break
      log[k].append({'q':q,'none':True})
    except Exception as e: log[k].append({'q':q,'err':str(e)[:150]})
open(f'{OUT}/log.json','w').write(json.dumps(log,ensure_ascii=False,indent=1))
