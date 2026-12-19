"""Give category pages x-default, a share image and CollectionPage JSON-LD; backs up and rolls back on failure."""
import datetime
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
import urllib.request

raise SystemExit('Archived: installed on 19 December 2026; inspect LocalSettings.php before any new run')
if os.geteuid()!=0: raise SystemExit('Run with sudo')
settings=Path('/applis/wiki/www/LocalSettings.php')
T='\t'
CHANGES=[
 # JSON-LD hook: accept categories.
 (T+"if ( !$title || !$title->exists() || $title->getNamespace() !== NS_MAIN ) {\n"+T+T+"return true;\n"+T+"}\n"+T+"$conf = $out->getConfig();\n"+T+"$url  = $title->getFullURL();",
  T+"if ( !$title || !$title->exists() || !in_array( $title->getNamespace(), [ NS_MAIN, NS_CATEGORY ], true ) ) {\n"+T+T+"return true;\n"+T+"}\n"+T+"$conf = $out->getConfig();\n"+T+"$url  = $title->getFullURL();"),
 # JSON-LD hook: a category is a collection of articles.
 (T+T+"'@type'            => 'Article',\n"+T+T+"'headline'         => $title->getText(),",
  T+T+"'@type'            => $title->getNamespace() === NS_CATEGORY ? 'CollectionPage' : 'Article',\n"+T+T+"'name'             => $title->getText(),\n"+T+T+"'headline'         => $title->getText(),"),
 # hreflang hook: x-default and fallback share image on categories too.
 (T+"// SEO : x-default vers la version francaise (langue de reference du wiki)\n"+T+"if ( $title->getNamespace() === NS_MAIN && $title->exists() ) {",
  T+"// SEO : x-default vers la version francaise (langue de reference du wiki), articles et categories\n"+T+"if ( in_array( $title->getNamespace(), [ NS_MAIN, NS_CATEGORY ], true ) && $title->exists() ) {"),
]
CATEGORIES={'fr':'Cat%C3%A9gorie:Concepts','en':'Category:Concepts','es':'Categor%C3%ADa:Conceptos','de':'Kategorie:Konzepte','nl':'Categorie:Concepten'}
ARTICLES={'fr':'Green_IT','en':'Green_IT','es':'Green_IT','de':'Green_IT','nl':'Green_IT'}
HOMES={'fr':'Accueil','en':'Main_Page','es':'Portada','de':'Hauptseite','nl':'Hoofdpagina'}

def html(lang,page):
    with urllib.request.urlopen('https://'+lang+'.wiki.isit-europe.org/nr/'+page,timeout=60) as response:
        return response.read().decode()

def types(page):
    found=[]
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>',page,re.S):
        data=json.loads(raw)
        found+=[item['@type'] for item in data.get('@graph',[data])]
    return found

def failure():
    try:
        for lang in CATEGORIES:
            category=html(lang,CATEGORIES[lang])
            if types(category)!=['CollectionPage']: return 'category JSON-LD: '+lang+' '+str(types(category))
            if 'hreflang="x-default"' not in category: return 'no x-default on category: '+lang
            if 'property="og:image"' not in category: return 'no og:image on category: '+lang
            article=html(lang,ARTICLES[lang])
            if types(article)!=['Article'] or 'hreflang="x-default"' not in article: return 'article changed: '+lang
            if 'WebSite' not in types(html(lang,HOMES[lang])): return 'home page changed: '+lang
    except Exception as error:
        return repr(error)

original=settings.read_text()
if all(new in original for old,new in CHANGES): raise SystemExit('Already installed; nothing changed')
for old,new in CHANGES:
    if original.count(old)!=1: raise SystemExit('Hook not found as expected; nothing changed. Inspect LocalSettings.php: '+old.splitlines()[0].strip())
patched=original
for old,new in CHANGES: patched=patched.replace(old,new)
backup=Path('/root/seo-20261219'); backup.mkdir(mode=0o700,exist_ok=True)
saved=backup/('LocalSettings.php.'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
shutil.copy2(settings,saved)
candidate=backup/'LocalSettings.candidate.php'
shutil.copy2(settings,candidate)
candidate.write_text(patched)
subprocess.run(['/usr/bin/php','-l',str(candidate)],check=True)
shutil.copyfile(candidate,settings)
candidate.unlink()
# PHP may serve the previous compiled file for a few seconds.
for attempt in range(6):
    time.sleep(5)
    error=failure()
    if not error: break
if error:
    shutil.copyfile(saved,settings)
    raise SystemExit('Rolled back to '+str(saved)+': '+error)
print('Category pages now carry x-default, og:image and CollectionPage JSON-LD. Backup:',saved)
