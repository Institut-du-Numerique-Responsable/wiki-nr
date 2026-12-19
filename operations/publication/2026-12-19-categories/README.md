# Catégories EN, ES, DE et NL : lot du 19 décembre 2026

Statut : publié et vérifié le 19 décembre 2026. Les révisions figurent dans `published.json` ; l'instantané `content/` contient ces pages dans leur version publiée.

## Constat

- NL : aucun des 20 articles n'avait de catégorie.
- DE : 26 articles sur 43 sans catégorie.
- ES et DE : aucune page de catégorie. ES mélangeait les préfixes `Categoría:` et `Category:`.
- EN, ES et DE reprenaient trois catégories à un seul article (`Responsible digital`, `Commons`, `Definitions` et leurs traductions).
- ES classait les indicateurs dans `Medición` et un article dans `Infraestructura`, sans équivalent dans les autres langues.

## Plan de classement

Les quatre wikis suivent le plan du wiki français. Une catégorie n'existe dans une langue que si un article la porte.

| FR | EN | ES | DE | NL |
|---|---|---|---|---|
| Concepts | Concepts | Conceptos | Konzepte | Concepten |
| Intelligence artificielle | Artificial intelligence | Inteligencia artificial | Künstliche Intelligenz | Kunstmatige intelligentie |
| Référentiels et méthodes | Frameworks and methods | Marcos de referencia y métodos | Referenzrahmen und Methoden | Referentiekaders en methoden |
| Réglementation | Regulation | Normativa | Regulierung | Regelgeving |
| Sécurité | Security | Seguridad | Sicherheit | Beveiliging |
| Accessibilité | Accessibility | (aucun article) | Barrierefreiheit | (aucun article) |
| Cycle de vie des équipements | Equipment life cycle | Ciclo de vida de los equipos | Lebenszyklus der Geräte | Levenscyclus van apparatuur |
| Labels et certifications | Labels and certifications | Sellos y certificaciones | Labels und Zertifizierungen | Labels en certificeringen |
| Acteurs | Organisations | Organizaciones | Organisationen | Organisaties |

Chaque article reçoit la catégorie de la fiche française qu'il traduit. Pour les fiches françaises sans catégorie, le classement suit le sujet : les indicateurs (PUE, CUE, WUE) et l'analyse du cycle de vie vont dans les référentiels, la fabrication, la fin de vie, le réemploi et le reconditionnement dans le cycle de vie des équipements.

Trois écarts volontaires avec le wiki français :

- NIS2 et Cyber Resilience Act portent aussi la catégorie Sécurité.
- Les codes de conduite IA portent aussi la catégorie Intelligence artificielle.
- ISO 14064 reste dans les référentiels, sans la catégorie Réglementation.

## Pages

136 pages, toutes listées dans `publication.json` :

- **98 articles reclassés** : 15 EN, 34 ES, 30 DE, 19 NL. Seules les lignes de catégorie changent.
- **29 pages de catégorie créées** : 4 EN, 8 ES, 9 DE, 8 NL. Chacune porte une phrase de description et les liens de langue vers la même catégorie des autres wikis.
- **5 pages de catégorie EN modifiées** : liens de langue ajoutés, descriptions de `Frameworks and methods` et `Regulation` ajustées.
- **4 pages d'accueil** (Main Page, Portada, Hauptseite, Hoofdpagina) : une ligne « toutes les catégories » sous la grille des thèmes.

Les originaux des 107 pages modifiées sont dans `before/`.

## Contrôles

`python3 check.py` prévisualise les 136 pages par l'API publique de chaque wiki, sans écriture : aucune erreur de parsing, chaque article porte au moins une catégorie, chaque catégorie utilisée a sa page dans le lot ou sur le wiki, aucun nouveau lien rouge, chaque lien de langue d'une page de catégorie mène à une page existante ou créée par le lot.

Les révisions de base correspondaient aux pages en ligne lors de la préparation.

## Limites

- Les pages de catégorie françaises ne changent pas : elles ne renvoient pas encore vers les quatre autres langues.
- Les noms de catégorie ES, DE et NL sont des traductions automatiques. Un locuteur natif doit les relire.
- Les fiches françaises sans catégorie (90 sur 244) restent hors du lot.
- Les liens rouges déjà présents dans Digital commons, Bien común digital, Digitale Gemeingüter et Huella de Carbono restent en place.
- Les pages d'accueil gardent leurs compteurs d'articles, périmés.

## Publication

`safe-edit.php` accepte ici l'espace de noms des catégories, en plus des articles. Publication effectuée sur le serveur avec :

```sh
sudo python3 /home/ggallon/wiki-drafts/2026-12-19-categories/publish.py
```

Le mode `publish` de cette copie archivée est désactivé. Après publication, les 136 pages en ligne étaient identiques au lot. Un export public de 629 pages a été vérifié et intégré à l'instantané.
