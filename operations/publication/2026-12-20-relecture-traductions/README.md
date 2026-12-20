# Relecture des traductions et des fiches sources : lot du 20 décembre 2026

Statut : publié et vérifié le 20 décembre 2026. Les révisions figurent dans `published.json` ; l'instantané `content/` contient ces pages dans leur version publiée.

## Pourquoi

L'utilisateur a repéré des défauts dans les traductions du lot `2026-12-20-traductions`. Six relecteurs, un ou deux par langue, ont comparé chacune des 68 traductions à sa source française et les ont corrigées selon `BRIEF.md`.

## Pages

72 pages modifiées, originaux dans `before/` :
- **68 traductions** : EN 10, ES 17, DE 20, NL 21.
- **4 fiches sources FR** : Réemploi, Obsolescence Programmée, Infobésité, Digital Cleanup Day.

## Corrections principales

- **Faux-sens** :
  - DE : « öffentlicher Dienst » pour « grand public » (Shadow AI) ; « mittlere Anfrage » pour la médiane (GEO, Generative KI).
  - NL : « bijwerking » (effet secondaire) pour « mise à jour » (GEO).
  - ES : « una cuarentena de incidentes » (Prompt debt).
- **Calques et faux amis** :
  - qualifier / qualified ;
  - editor, gestos, retomar ;
  - flandricismes en NL ;
  - « intellektuelle Schuld » (culpabilité), devenu « intellektuelle Schulden ».
- **Termes inventés présentés comme établis** : « Prüfsteuer », « Digitale Fresco », « Klimapuzzle ». Les relecteurs les ont remplacés par une description ou par le nom réel (Fresque du numérique, en anglais *Digital Collage*).
- **Typographie de chaque langue** : guillemets, séparateurs de milliers, pourcentages, titres de section alignés sur les fiches existantes.
- **Phrase « le terme reste peu employé en français »** : retirée des traductions de Prompt debt.

## Fiches sources FR

- **Réemploi** : coquilles et accords corrigés ; guillemets appariés ; action 5 citée correctement ; section Références avec `<references />` ; catégorie Cycle de vie des équipements.
- **Obsolescence Programmée** (corrections reportées en EN et en NL) :
  - article L. 441-2 du Code de la consommation (ancien L. 213-4-1) ;
  - loi REEN n° 2021-1485 du 15 novembre 2021, à la place de « adoptée en première lecture en juin 2021 » ;
  - lien du Sénat vers la page du rapport ;
  - fiche « Comment faire durer son ordinateur ? » attribuée au site de négaWatt, à la place de Negaoctet ;
  - `<references />` ; catégorie Cycle de vie des équipements.
- **Infobésité** : guillemets, « eux-mêmes », première personne retirée, paramètres de suivi retirés du lien The Conversation, catégorie Concepts.
- **Digital Cleanup Day** : tirets cadratins remplacés, catégorie Concepts.

Les sections « Voir aussi » des traductions ne gardent que les liens vers des pages existantes, sans doublon.

## Contrôles

L'API de chaque wiki a prévisualisé les 72 pages : aucun lien rouge, aucun avertissement, aucune catégorie manquante, quatre liens de langue par page. Les révisions de base correspondaient aux pages en ligne. Après publication, le contenu en ligne correspond aux fichiers du lot pour les 72 pages. Un export public complet (712 pages) a remplacé `content/`.

Publication effectuée sur le serveur avec :

```sh
sudo python3 /home/ggallon/wiki-drafts/2026-12-20-relecture-traductions/publish.py
```

Le mode `publish` de cette copie archivée est désactivé, comme celui de la copie sur le serveur.

## Limites

- Relecture faite par des agents d'IA, pas par des locuteurs natifs.
- Les traductions préexistantes d'Obsolescence programmée (ES, DE) n'ont pas reçu les corrections factuelles faites en FR, EN et NL.
- « automatiseringsbias » (NL, AI Act article 14) et « Digital Collage » n'ont pas été vérifiés dans les textes officiels.
