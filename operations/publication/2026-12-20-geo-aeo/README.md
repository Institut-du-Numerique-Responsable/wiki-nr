# GEO et AEO : lot du 20 décembre 2026

Statut : publié et vérifié le 20 décembre 2026. Les révisions figurent dans `published.json` ; l'instantané `content/` contient ces pages dans leur version publiée.

## Pages

- **FR** : Generative Engine Optimization (révision 1076), nouvelle page ;
- **FR** : Answer Engine Optimization (révision 1077), nouvelle page ;
- **FR** : GEO (révision 1078), redirection ;
- **FR** : AEO (révision 1079), redirection ;
- **FR** : Optimisation pour les moteurs génératifs (révision 1080), redirection ;
- **FR** : Optimisation pour les moteurs de réponse (révision 1081), redirection ;
- **FR** : AI slop (révision 1082), modifiée à partir de la révision 1018, conservée dans `before/` ;
- **FR** : Ipromptisme (révision 1083), modifiée à partir de la révision 1072, conservée dans `before/`.

## Contenu

Les fiches GEO et AEO définissent chaque terme, le situent par rapport au SEO et analysent ses incidences sur le numérique responsable. Points convergents : contenus sourcés, HTML sémantique, accessibilité, une page à jour plutôt que plusieurs pages proches. Points de vigilance : inflation de contenus et AI slop, charge des robots d'exploration, coût énergétique des réponses générées, recherches sans clic et financement de l'information, manipulation des réponses, dépendance à quelques moteurs. Les exemples sont des cas illustratifs, pas des faits sourcés.

Sources lues le 20 décembre 2026 : Aggarwal et al., KDD 2024 (arXiv 2311.09735) ; Google Search Central (fonctions d'IA, extraits optimisés) ; llmstxt.org ; Pew Research Center (22 juillet 2025) ; Cloudflare (29 août 2025) ; Wikimedia Foundation (1er avril 2025) ; Google Cloud (21 août 2025) ; Epoch AI (7 février 2025). Le rapport *Electricity 2024* de l'AIE et l'article de NewsGuard sur le réseau Pravda n'ont pas pu être vérifiés ; la fiche ne les cite pas.

La fiche AI slop renvoie vers GEO et AEO. La fiche Ipromptisme reçoit, à la demande de l'utilisateur, un avertissement en tête : le wiki s'appuie sur une notion en cours de construction.

## Contrôles

Avant publication, l'API du wiki a prévisualisé les huit pages : aucun avertissement de parsing, aucun lien rouge hors les fiches créées par le lot. Les révisions de base correspondaient aux pages en ligne. Après publication, aucune page ne contient de lien rouge et les redirections GEO et AEO aboutissent. Un export public complet (636 pages) a remplacé `content/` ; il ne diffère de l'instantané précédent que par ces pages, l'index FR et le manifeste.

Publication effectuée sur le serveur avec :

```sh
sudo python3 /home/ggallon/wiki-drafts/2026-12-20-geo-aeo/publish.py
```

Le mode `publish` de cette copie archivée est désactivé, comme celui de la copie sur le serveur.

## Limites

- Pas de version EN, ES, DE ou NL.
- Aucune source publique ne compare l'empreinte d'une réponse générée à celle d'une visite de page ; la fiche AEO le dit.
- Les chiffres d'énergie portent sur des assistants conversationnels, pas sur les AI Overviews.
