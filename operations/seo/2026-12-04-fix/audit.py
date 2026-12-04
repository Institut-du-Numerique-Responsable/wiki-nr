import sys,json,urllib.request,urllib.parse,gzip,re,datetime,concurrent.futures,xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
OUT=Path(sys.argv[1]); ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
def get(url,ua='wiki-nr-seo-audit/1.0'):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':ua}),timeout=30) as r:return r.read(),dict(r.headers),r.status,r.url
def api(host,**p):return json.loads(get(host+'/api.php?'+urllib.parse.urlencode(dict(format='json',formatversion=2,**p)))[0])
class Head(HTMLParser):
 def __init__(self):super().__init__();self.meta=[];self.links=[];self.h1=0
 def handle_starttag(self,t,a):
  if t=='meta':self.meta.append(dict(a))
  if t=='link':self.links.append(dict(a))
  if t=='h1':self.h1+=1
report={'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sites':[]}
for lang in ['fr','en','es','de','nl']:
 host=f'https://{lang}.wiki.isit-europe.org';robots=get(host+'/robots.txt')[0].decode();llms,lh,_,_=get(host+'/llms.txt');llms=llms.decode()
 sitemap=re.search(r'Sitemap: (\S+)',robots)[1];idx=ET.fromstring(get(sitemap)[0]);urls={}
 for loc in idx.findall('.//s:loc',ns):
  data=get(loc.text)[0];data=gzip.decompress(data) if data[:2]==b'\x1f\x8b' else data
  for e in ET.fromstring(data).findall('s:url',ns):urls[urllib.parse.unquote(e.find('s:loc',ns).text)]=e.findtext('s:lastmod',default='',namespaces=ns)
 pages=[];cont={}
 while True:
  d=api(host,action='query',generator='allpages',gapnamespace=0,gapfilterredir='nonredirects',gaplimit=500,prop='info|revisions',inprop='url',rvprop='timestamp',**cont);pages+=d['query']['pages']
  if 'continue' not in d:break
  cont=d['continue']
 changed=[p for p in pages if p['revisions'][0]['timestamp']>='2026-12-03T23:00:00Z']
 def check(p):
  data,h,status,url=get(p['fullurl']);html=data.decode();head=Head();head.feed(html);meta={m.get('name',m.get('property','')):m.get('content') for m in head.meta};canonical=[l.get('href') for l in head.links if l.get('rel')=='canonical'];key=urllib.parse.unquote(p['fullurl']);jlds=re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',html,re.S)
  return dict(title=p['title'],url=p['fullurl'],revision=p['revisions'][0]['timestamp'],status=status,canonical=canonical,description=meta.get('description'),robots=meta.get('robots'),x_robots=h.get('X-Robots-Tag'),h1=head.h1,hreflang=[l for l in head.links if 'hreflang' in l],jsonld=[json.loads(s) for s in jlds],sitemap_lastmod=urls.get(key),in_llms=key in urllib.parse.unquote(llms),title_tag=re.findall(r'<title>(.*?)</title>',html,re.S))
 sample=changed or pages[:2]
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:checks=list(pool.map(check,sample))
 result=dict(language=lang,articles=len(pages),sitemap_urls=len(urls),missing_from_sitemap=[p['title'] for p in pages if urllib.parse.unquote(p['fullurl']) not in urls],missing_from_llms=[p['title'] for p in pages if urllib.parse.unquote(p['fullurl']) not in urllib.parse.unquote(llms)],llms_last_modified=lh.get('Last-Modified'),changed_today=len(changed),checks=checks)
 report['sites'].append(result)
 print(lang,'articles',len(pages),'changed',len(changed),'missing sitemap',result['missing_from_sitemap'],'missing llms',result['missing_from_llms'],flush=True)
OUT.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
for ua in ['Googlebot','bingbot','OAI-SearchBot','ChatGPT-User','Claude-SearchBot','PerplexityBot']:
 d,h,s,u=get('https://fr.wiki.isit-europe.org/nr/Shadow_AI',ua);print('UA',ua,s,len(d),h.get('X-Robots-Tag'))
