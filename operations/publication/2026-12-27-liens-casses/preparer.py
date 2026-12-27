"""Construit les brouillons depuis les versions en ligne, puis les prévisualise par l'API."""
import hashlib
import json
from check import ROOT, request
from publish import page

def voir_aussi(*liens):
    return [('* [[' + l + ']]\n', '') for l in liens]

LOT = {
    ('fr', 'Commun numérique'): [
        ('[[Elinor Ostrom]]', 'Elinor Ostrom'),
        ('le [[numérique responsable]]', 'le [[Numérique Responsable|numérique responsable]]'),
        ('* [[Numérique responsable]]', '* [[Numérique Responsable]]'),
        ('* [[Données ouvertes]]', '* [[Open Data|Données ouvertes]]'),
        ('[[Catégorie:Numérique responsable]]\n[[Catégorie:Communs]]\n[[Catégorie:Définitions]]', '[[Catégorie:Concepts]]'),
    ],
    ('fr', 'Indice de réparabilité'): [('1{{er}} janvier', '1<sup>er</sup> janvier')],
    ('fr', 'Effet Rebond'): [('ISBN 9782283032152', '<nowiki>ISBN</nowiki> 9782283032152')],
    ('fr', "Commission Nationale de l'Informatique et des Libertés"): [
        ("{{DISPLAYTITLE:CNIL (Commission Nationale de l'Informatique et des Libertés)}}\n", ''),
    ],
    ('en', 'Digital commons'): [
        ('[[Elinor Ostrom]]', 'Elinor Ostrom'),
        ('[[responsible digital|', '[[Sustainable IT|'),
        ('* [[Responsible digital]]', '* [[Sustainable IT]]'),
    ] + voir_aussi('Free and open-source software', 'Open source', 'Open data'),
    ('de', 'Digitale Gemeingüter'): [
        ('[[Elinor Ostrom]]', 'Elinor Ostrom'),
        ('um [[digitale Verantwortung]]', 'um [[Verantwortungsvolle Digitalisierung|digitale Verantwortung]]'),
        ('* [[Digitale Verantwortung]]', '* [[Verantwortungsvolle Digitalisierung]]'),
    ] + voir_aussi('Freie und quelloffene Software', 'Open Source', 'Offene Daten'),
    ('es', 'Bien común digital'): [
        ('[[Elinor Ostrom]]', 'Elinor Ostrom'),
        ('el [[digital responsable]]', 'el [[TI Responsable|digital responsable]]'),
        ('* [[Digital responsable]]', '* [[TI Responsable]]'),
    ] + voir_aussi('Software libre', 'Código abierto', 'Datos abiertos'),
    ('es', 'Ecodiseño'): [(' · [[Accesibilidad Digital]]', '')],
    ('es', 'Huella de Carbono'): [
        ('[[Gases de Efecto Invernadero|gases de efecto invernadero]]', 'gases de efecto invernadero'),
        ('el [[Balance de Carbono]]', 'el Balance de Carbono'),
        (' · [[Balance de Carbono]]', ''),
        (' · [[Gases de Efecto Invernadero]]', ''),
    ],
    ('es', 'Sobriedad Digital'): [('[[RGPD]]', 'RGPD'), ('[[Low Tech]]', '[[Low tech]]')],
    ('es', 'Efecto Rebote'): [
        ('[[Paradoja de Jevons|paradoja de Jevons]]', 'paradoja de Jevons'),
        ('* [[Paradoja de Jevons]] · ', '* '),
    ],
}

manifeste, erreurs = [], 0
for (langue, titre), remplacements in LOT.items():
    revision, avant = page(langue, titre)
    apres = avant
    for ancien, nouveau in remplacements:
        if apres.count(ancien) != 1:
            raise SystemExit(f'{langue} {titre} : {apres.count(ancien)} occurrence(s) de {ancien!r}')
        apres = apres.replace(ancien, nouveau)
    for dossier, texte in (('before/' + langue, avant), (langue, apres)):
        (ROOT / dossier).mkdir(parents=True, exist_ok=True)
        (ROOT / dossier / (titre + '.wiki')).write_text(texte)
    rendu = request(langue, action='parse', title=titre, text=apres, contentmodel='wikitext', prop='links|templates|categories|text')['parse']
    absents = [l['*'] for c in ('links', 'templates') for l in rendu[c] if 'exists' not in l]
    absents += ['cat:' + c['*'] for c in rendu['categories'] if 'missing' in c]
    absents += ['redlink'] * rendu['text']['*'].count('redlink=1')
    erreurs += len(absents)
    print(langue, titre, revision, absents or 'OK')
    manifeste.append({'language': langue, 'title': titre, 'file': f'{langue}/{titre}.wiki',
                      'base_revision': revision, 'sha256': hashlib.sha256(apres.encode()).hexdigest()})
(ROOT / 'publication.json').write_text(json.dumps(manifeste, ensure_ascii=False, indent=2) + '\n')
raise SystemExit(1 if erreurs else 0)
