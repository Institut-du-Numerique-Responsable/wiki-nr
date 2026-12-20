# Traductions EN, ES, DE et NL : lot du 20 décembre 2026

Statut : publié le 20 décembre 2026 par l'utilisateur sur le serveur, puis vérifié. Les révisions figurent dans `published.json` ; l'instantané `content/` contient ces pages dans leur version publiée.

## Pages

113 pages : 76 nouvelles et 37 modifiées.

- **Nouvelles traductions (68)** : EN 10, ES 17, DE 20, NL 21. Les titres par langue figurent dans `titles.json`.
  - GEO et AEO dans les quatre langues.
  - Termes de l'IA (AI slop, Slop grenade, Cognitive surrender, Verification tax, Intellectual debt, Prompt debt, Agent sprawl, Harness engineering, Shadow AI, IA générative, IA agentique) en ES, DE et NL, là où ils manquaient.
  - Concepts NR (Dark Data, Données ROT, Infobésité, Prompt, Illectronisme, Réemploi, Digital Cleanup Day, Obsolescence programmée) dans les langues manquantes.
- **Redirections (8)** : GEO et AEO dans chaque langue.
- **Pages modifiées (37)** : FR 21, EN 11, ES 4, DE 1. Seuls les liens de langue changent ; les originaux sont dans `before/`.

Chaque fiche porte quatre liens de langue.

## Méthode

Les fiches ont été traduites à partir de la version française, selon `BRIEF.md`. Les liens internes suivent les tables `linkmap-<lang>.json`. Un lien sans équivalent dans la langue cible devient du texte simple ; les sections « Voir aussi » ne gardent que les liens. `assemble.py` ajoute les redirections et les liens de langue, conserve les originaux et produit `publication.json`.

## Contrôles

Avant publication, l'API de chaque wiki a prévisualisé les 113 pages : aucun lien rouge, aucun avertissement, aucune catégorie manquante, quatre liens de langue par fiche. Après publication, le contenu en ligne correspond aux fichiers du lot pour les 113 pages, sans lien rouge. Un export public complet (712 pages) a remplacé `content/`.

Publication effectuée par l'utilisateur, le `sudo` du serveur demandant un mot de passe :

```sh
ssh -t rise 'sudo python3 ~/wiki-drafts/2026-12-20-traductions/publish.py'
```

Le mode `publish` de cette copie archivée est désactivé, comme celui de la copie sur le serveur.

## Limites

- Les traductions ont été contrôlées sur les liens, les adresses et les références. Une relecture par un locuteur natif reste souhaitable.
- Les équivalents des termes anglais proposés entre parenthèses (« kognitive Kapitulation », « rendición cognitiva », « verificatiebelasting », etc.) sont descriptifs ; leur usage n'a pas été vérifié.
- La fiche Ipromptisme reste en français seulement : les traductions mentionnent le terme dans le texte, sans lien.
- Les sources de Réemploi et d'Obsolescence programmée contenaient des fautes et une section de références vide ; les traductions corrigent la forme sans ajouter de faits, la page FR n'a pas été corrigée.
- Fiches FR Infobésité, Réemploi, Digital Cleanup Day et Obsolescence programmée sans catégorie en français ; leurs traductions en ont une.
