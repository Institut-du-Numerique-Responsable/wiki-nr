"""Extend the self-referencing hreflang link to category pages; backs up and rolls back on failure."""
import datetime
import os
from pathlib import Path
import shutil
import subprocess
import time
import urllib.request

raise SystemExit('Archived: already installed on 19 December 2026')
if os.geteuid()!=0: raise SystemExit('Run with sudo')
settings=Path('/applis/wiki/www/LocalSettings.php')
OLD="""\t// SEO: include this language in the alternate-language cluster.
\tif ( $title->getNamespace() === NS_MAIN && $title->exists() ) {"""
NEW="""\t// SEO: include this language in the alternate-language cluster (articles and categories).
\tif ( in_array( $title->getNamespace(), [ NS_MAIN, NS_CATEGORY ], true ) && $title->exists() ) {"""
PAGES={'fr':'Cat%C3%A9gorie:Concepts','en':'Category:Concepts','es':'Categor%C3%ADa:Conceptos','de':'Kategorie:Konzepte','nl':'Categorie:Concepten'}
HOMES={'fr':'Accueil','en':'Main_Page','es':'Portada','de':'Hauptseite','nl':'Hoofdpagina'}

def html(lang,page):
    with urllib.request.urlopen('https://'+lang+'.wiki.isit-europe.org/nr/'+page,timeout=60) as response:
        return response.read().decode()

original=settings.read_text()
if NEW in original: raise SystemExit('Already installed; nothing changed')
if original.count(OLD)!=1: raise SystemExit('Hook not found as expected; nothing changed. Inspect LocalSettings.php')
backup=Path('/root/seo-20261219'); backup.mkdir(mode=0o700,exist_ok=True)
saved=backup/('LocalSettings.php.'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
shutil.copy2(settings,saved)
candidate=backup/'LocalSettings.candidate.php'
shutil.copy2(settings,candidate)
candidate.write_text(original.replace(OLD,NEW))
subprocess.run(['/usr/bin/php','-l',str(candidate)],check=True)
shutil.copyfile(candidate,settings)
candidate.unlink()
def failure():
    try:
        for lang in PAGES:
            if 'hreflang="'+lang+'"' not in html(lang,PAGES[lang]): return 'no self hreflang on category: '+lang
            if 'hreflang="'+lang+'"' not in html(lang,HOMES[lang]): return 'home page lost its hreflang: '+lang
    except Exception as error:
        return str(error)

# PHP may serve the previous compiled file for a few seconds.
for attempt in range(6):
    time.sleep(5)
    error=failure()
    if not error: break
if error:
    shutil.copyfile(saved,settings)
    raise SystemExit('Rolled back to '+str(saved)+': '+error)
print('Category pages now carry their own hreflang. Backup:',saved)
