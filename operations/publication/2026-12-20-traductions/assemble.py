"""Assemble the translation batch: redirects, language links, originals, manifest and preview."""
import hashlib
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import request

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT.parent.parent.parent / 'content'
LANGS = ['fr', 'en', 'es', 'de', 'nl']
TITLES = json.loads((ROOT / 'titles.json').read_text())
LINK = re.compile(r'\n*\[\[(fr|en|es|de|nl):[^\]]*\]\]', re.I)


def live(lang, title):
    p = next(iter(request(lang, action='query', titles=title, prop='revisions',
                          rvprop='ids|content', rvslots='main')['query']['pages'].values()))
    if 'missing' in p:
        return 0, None
    r = p['revisions'][0]
    return r['revid'], r['slots']['main']['*']


def with_links(text, lang, concept):
    body = LINK.sub('', text).rstrip('\n')
    others = [(l, concept if l == 'fr' else TITLES[concept][l]) for l in LANGS if l != lang]
    return body + '\n\n' + '\n'.join(f'[[{l}:{t}]]' for l, t in others) + '\n'


def main():
    items = []
    for concept in TITLES:
        for lang in LANGS:
            title = concept if lang == 'fr' else TITLES[concept][lang]
            path = ROOT / lang / (title + '.wiki')
            rev, current = live(lang, title)
            if rev:
                if path.exists():
                    sys.exit(f'Translation written over an existing page: {lang} {title}')
                (ROOT / 'before' / lang).mkdir(parents=True, exist_ok=True)
                (ROOT / 'before' / lang / (title + '.wiki')).write_text(current)
                source = current
            else:
                if not path.exists():
                    sys.exit(f'Missing translation: {lang} {title}')
                source = path.read_text()
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(with_links(source, lang, concept))
            items.append((lang, title, rev))
    for lang in ['en', 'es', 'de', 'nl']:
        for short, target in [('GEO', 'Generative Engine Optimization'), ('AEO', 'Answer Engine Optimization')]:
            rev, _ = live(lang, short)
            if rev:
                sys.exit(f'Redirect title exists: {lang} {short}')
            (ROOT / lang / (short + '.wiki')).write_text(f'#REDIRECT [[{target}]]\n')
            items.append((lang, short, 0))
    # New pages first, so that every preview and save finds its link targets.
    items.sort(key=lambda i: (i[2] != 0, i[1] in ('GEO', 'AEO')))
    manifest = []
    for lang, title, rev in items:
        text = (ROOT / lang / (title + '.wiki')).read_text()
        manifest.append(dict(language=lang, title=title, file=f'{lang}/{title}.wiki', base_revision=rev,
                             sha256=hashlib.sha256(text.encode()).hexdigest()))
    (ROOT / 'publication.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print(len(manifest), 'pages,', sum(1 for m in manifest if m['base_revision']), 'modified')


def preview():
    manifest = json.loads((ROOT / 'publication.json').read_text())
    batch = {(m['language'], m['title']) for m in manifest}
    problems = 0
    for m in manifest:
        text = (ROOT / m['file']).read_text()
        r = request(m['language'], action='parse', title=m['title'], text=text, contentmodel='wikitext',
                    prop='links|langlinks|parsewarnings|categories', pst=1)['parse']
        red = [l['*'] for l in r['links'] if 'exists' not in l and (m['language'], l['*']) not in batch]
        cats = [c['*'] for c in r['categories'] if 'missing' in c]
        langs = len(r['langlinks'])
        redirect = text.startswith('#REDIRECT')
        if red or cats or r.get('parsewarnings') or (not redirect and langs != 4):
            problems += 1
            print(m['language'], m['title'], 'red:', red, 'missing cats:', cats,
                  'warn:', r.get('parsewarnings'), 'langlinks:', langs)
    print('Previewed', len(manifest), 'pages,', problems, 'with problems')


if __name__ == '__main__':
    preview() if sys.argv[1:] == ['preview'] else main()
