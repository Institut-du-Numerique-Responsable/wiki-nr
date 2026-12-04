"""Purge public article render caches, then refresh discovery files on the server."""
import json
import subprocess
import urllib.parse
import urllib.request


def api(lang, params, post=False):
    url = f'https://{lang}.wiki.isit-europe.org/api.php'
    data = urllib.parse.urlencode(dict(format='json', formatversion=2, **params)).encode()
    req = urllib.request.Request(url if post else url + '?' + data.decode(),
                                 data=data if post else None,
                                 headers={'User-Agent': 'wiki-nr-seo-refresh/1.0'})
    with urllib.request.urlopen(req, timeout=60) as response:
        result = json.load(response)
    if 'error' in result:
        raise RuntimeError(result['error'])
    return result


for lang in ['fr', 'en', 'es', 'de', 'nl']:
    ids, continuation = [], {}
    while True:
        result = api(lang, dict(action='query', list='allpages', apnamespace=0,
                               apfilterredir='nonredirects', aplimit=500, **continuation))
        ids.extend(str(p['pageid']) for p in result['query']['allpages'])
        if 'continue' not in result:
            break
        continuation = result['continue']
    for offset in range(0, len(ids), 50):
        batch = ids[offset:offset + 50]
        result = api(lang, dict(action='purge', pageids='|'.join(batch)), post=True)
        if len(result.get('purge', [])) != len(batch) or not all('purged' in p for p in result['purge']):
            raise RuntimeError(result)
    print(f'{lang}: {len(ids)} article render caches purged', flush=True)
subprocess.run(['/usr/local/bin/wiki-refresh-sitemaps'], check=True)
subprocess.run(['/usr/local/bin/wiki-generate-llms'], check=True)
