"""Read-only preview of the category batch through the public MediaWiki API."""
import json
from pathlib import Path
import urllib.parse
import urllib.request

ROOT=Path(__file__).resolve().parent

def request(lang,**params):
    with urllib.request.urlopen('https://'+lang+'.wiki.isit-europe.org/api.php',data=urllib.parse.urlencode(dict(params,format='json')).encode(),timeout=60) as response:
        result=json.load(response)
    if 'error' in result:
        raise RuntimeError(result['error'])
    return result

def main():
    manifest=json.loads((ROOT/'publication.json').read_text())
    planned={(i['language'],i['title']) for i in manifest}
    errors=[]
    for item in manifest:
        lang,title=item['language'],item['title']
        text=(ROOT/item['file']).read_text()
        parsed=request(lang,action='parse',title=title,text=text,contentmodel='wikitext',prop='categories|links|langlinks|parsewarnings',disablelimitreport=1)['parse']
        for warning in parsed['parsewarnings']:
            errors.append((lang,title,'warning',warning))
        prefix=request(lang,action='query',meta='siteinfo',siprop='namespaces')['query']['namespaces']['14']['*'] if not hasattr(main,lang) else getattr(main,lang)
        setattr(main,lang,prefix)
        categories=[c['*'].replace('_',' ') for c in parsed['categories']]
        for category in categories:
            if (lang,prefix+':'+category) not in planned and 'missing' in next(c for c in parsed['categories'] if c['*'].replace('_',' ')==category):
                errors.append((lang,title,'category without page',category))
        if ':' not in title and not categories and title not in ('Accueil','Main Page','Portada','Hauptseite','Hoofdpagina'):
            errors.append((lang,title,'no category',''))
        before=ROOT/'before'/(lang+'-'+title.replace(':','-').replace('/','-')+'.wiki')
        old=before.read_text() if before.exists() else ''
        for link in parsed['links']:
            # A red link already present before this batch is out of scope.
            if 'exists' not in link and (lang,link['*']) not in planned and '[['+link['*'] not in old:
                errors.append((lang,title,'red link',link['*']))
        if title.split(':')[0]==prefix:
            for ll in parsed['langlinks']:
                target=ll['*']
                if (ll['lang'],target) in planned: continue
                page=next(iter(request(ll['lang'],action='query',titles=target)['query']['pages'].values()))
                if 'missing' in page: errors.append((lang,title,'language link to missing page',ll['lang']+':'+target))
            if len(parsed['langlinks'])<1: errors.append((lang,title,'no language link',''))
    for error in errors: print(*error,sep=' | ')
    print(len(manifest),'pages previewed,',len(errors),'problems')
    return 1 if errors else 0

if __name__=='__main__':
    raise SystemExit(main())
