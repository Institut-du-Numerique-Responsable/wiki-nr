# Termes du guide BP-AIR : lot du 19 décembre 2026

Statut : brouillon, non publié. Le wiki en ligne ne contient aucune de ces pages.

Le guide [BP-AIR](https://institut-du-numerique-responsable.github.io/BP-AIR/) renvoie vers le wiki pour son vocabulaire. Ce lot ajoute les termes du numérique responsable que le guide emploie et que le wiki ne définissait pas.

Nouvelles fiches (FR) :

- **Architecture Informatique Responsable** : la démarche et le groupe de travail de l'INR ;
- **Équation de Kaya** : l'identité d'origine et sa transposition au système d'information ;
- **Données ROT** : redondantes, obsolètes, triviales, et leur différence avec les dark data ;
- **Dette d'intégration** : flux, copies et dépendances non maîtrisés ;
- **Loi REEN** : loi n° 2021-1485 du 15 novembre 2021 ;
- **Maturité Numérique Responsable** : maturité et performance, guide INR/ISIT de 2024.

Redirections (FR) : AIR, ROT, REEN, Identité de Kaya, Scope 1, Scope 2 et Scope 3 (ces trois dernières vers GHG Protocol).

## Contrôles faits le 19 décembre 2026

L'API du wiki a prévisualisé chaque page : aucune erreur de parsing, aucun lien rouge hors des pages du lot, catégories existantes. Aucun des treize titres n'existe en ligne.

## Points à relire avant publication

- **Loi REEN** : la liste des dispositions vient de la page Vie publique et de la fiche D1 du guide. Le texte de Légifrance n'a pas pu être relu (accès refusé aux robots).
- **Équation de Kaya** : la date de 1990 vient du quatrième rapport du GIEC, qui cite Kaya (1990). Le guide BP-AIR indique 1993.
- Les six fiches n'existent qu'en français. Aucun lien de langue.

## Publication

Copier le dossier sur le serveur, puis :

```sh
sudo python3 /home/ggallon/wiki-drafts/2026-12-19-bp-air/publish.py
```

Après publication : noter les révisions dans `published.json`, déplacer le lot dans `operations/publication/`, désactiver son mode `publish` et refaire l'instantané `content/`.
