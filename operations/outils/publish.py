"""Publie sur le wiki le lot JSON reçu sur l'entrée standard.

Installé sur rise dans /usr/local/lib/wiki-publish (root, non modifiable par les
utilisateurs) et lancé sous www-data2, jamais sous root. Le lot n'apporte que des
textes : aucun code ni chemin de fichier. « --essai » ne modifie aucune page.
"""
import hashlib
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

LANGUES = ('fr', 'en', 'es', 'de', 'nl')
EDITEUR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'safe-edit.php')


def page(langue, titre):
    """Révision et texte en ligne ; (0, '') si la page n'existe pas."""
    donnees = urllib.parse.urlencode(dict(action='query', titles=titre, prop='revisions',
                                          rvprop='ids|content', rvslots='main', format='json')).encode()
    with urllib.request.urlopen(f'https://{langue}.wiki.isit-europe.org/api.php', data=donnees, timeout=60) as reponse:
        resultat = json.load(reponse)
    if 'error' in resultat:
        raise SystemExit(f"Erreur de l'API : {resultat['error']}")
    fiche = next(iter(resultat['query']['pages'].values()))
    if 'missing' in fiche:
        return 0, ''
    revision = fiche['revisions'][0]
    return revision['revid'], revision['slots']['main']['*']


def identique(en_ligne, attendu):
    return en_ligne == attendu or en_ligne == attendu.rstrip('\n')


def editer(langue, titre, base, resume, texte=None):
    """Sans texte, contrôle seulement la révision."""
    commande = ['/usr/bin/php', EDITEUR, f'--wiki={langue}_wiki', f'--base={base}', f'--resume={resume}']
    if texte is None:
        commande.append('--dry-run')
    environnement = {'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8', 'SERVER_NAME': 'wiki.isit-europe.org',
                     'HTTP_HOST': f'{langue}.wiki.isit-europe.org'}
    subprocess.run(commande + ['--', titre], input=(texte or '').encode(), env=environnement, cwd='/', check=True)


def valider(lot):
    if not isinstance(lot.get('resume'), str) or not lot['resume'].strip():
        raise SystemExit('Résumé de modification manquant')
    if not lot.get('pages'):
        raise SystemExit('Lot vide')
    for p in lot['pages']:
        if p['language'] not in LANGUES or type(p['base_revision']) is not int or p['base_revision'] < 0:
            raise SystemExit(f"Entrée invalide : {p['title']}")
        if not p['text'].strip() or hashlib.sha256(p['text'].encode()).hexdigest() != p['sha256']:
            raise SystemExit(f"Texte vide ou modifié : {p['title']}")


def publier(lot):
    valider(lot)
    a_faire = []
    for p in lot['pages']:
        revision, en_ligne = page(p['language'], p['title'])
        if identique(en_ligne, p['text']):
            print('Déjà en ligne :', p['language'], p['title'], flush=True)
            continue
        if revision != p['base_revision']:
            raise SystemExit(f"Page modifiée depuis la préparation, rien n'est publié : {p['title']}")
        editer(p['language'], p['title'], revision, lot['resume'])
        a_faire.append(p)
    for p in a_faire:
        editer(p['language'], p['title'], p['base_revision'], lot['resume'], p['text'])
        revision, en_ligne = page(p['language'], p['title'])
        if not identique(en_ligne, p['text']):
            raise SystemExit(f"Le texte enregistré diffère : {p['title']}")
        print('Publié et vérifié :', p['language'], p['title'], revision, flush=True)
    print('Lot publié et vérifié.')


if __name__ == '__main__':
    if os.geteuid() == 0:
        raise SystemExit('Refus de tourner sous root : utiliser sudo -u www-data2')
    if sys.argv[1:] == ['--essai']:
        titre = 'Commun numérique'
        editer('fr', titre, page('fr', titre)[0], 'essai')
        print('Essai réussi, aucune page modifiée.')
    else:
        publier(json.load(sys.stdin))
