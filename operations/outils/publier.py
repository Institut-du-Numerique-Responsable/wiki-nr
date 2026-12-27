"""Envoie un lot sur rise et le publie. À lancer dans un Terminal (code TOTP, mot de passe sudo).

Usage : python3 operations/outils/publier.py operations/publication/<lot> "Résumé de modification"
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

COMMANDE = 'cd / && sudo -u www-data2 /usr/bin/python3 -I /usr/local/lib/wiki-publish/publish.py < "$HOME/wiki-drafts/{}.json"'


def assembler(dossier, resume):
    pages = []
    for p in json.loads((dossier / 'publication.json').read_text()):
        texte = (dossier / p['file']).read_text()
        if hashlib.sha256(texte.encode()).hexdigest() != p['sha256']:
            raise SystemExit('Brouillon modifié depuis la préparation : ' + p['title'])
        pages.append({c: p[c] for c in ('language', 'title', 'base_revision', 'sha256')} | {'text': texte})
    return {'resume': resume, 'pages': pages}


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    dossier = Path(sys.argv[1]).resolve()
    if not re.fullmatch(r'[a-z0-9-]+', dossier.name):
        raise SystemExit('Nom de lot invalide : ' + dossier.name)
    lot = json.dumps(assembler(dossier, sys.argv[2]), ensure_ascii=False).encode()
    environnement = dict(os.environ, TERM='xterm-256color')
    subprocess.run(['ssh', 'rise', f'mkdir -p ~/wiki-drafts && cat > ~/wiki-drafts/{dossier.name}.json'],
                   input=lot, env=environnement, check=True)
    raise SystemExit(subprocess.run(['ssh', '-t', 'rise', COMMANDE.format(dossier.name)], env=environnement).returncode)
