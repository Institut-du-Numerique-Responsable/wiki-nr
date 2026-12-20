# Brief de traduction (lot 2026-12-20-traductions)

Repo : /Volumes/Ugreen/projects/inr/wiki-nr. Wiki MediaWiki du numérique responsable (NR), cinq langues. Le français est la version de référence.

## Tâche

Traduire des fiches FR (`content/fr/<Titre FR>.wiki`) vers une langue cible et écrire chaque traduction dans
`operations/publication/2026-12-20-traductions/<lang>/<Titre cible>.wiki` (titre cible exact, espaces, pas d'underscore dans le nom de fichier).

Titres cibles : `titles.json` (clé = titre FR). Ne crée QUE les pages listées dans ta mission.

## Règles

1. Traduire le sens complet de la fiche FR, section par section, sans couper ni ajouter de faits. Conserver la structure (titres `==`, listes, exemple illustratif et sa mention « cas illustratif », section « Voir aussi » / références).
2. **Références `<ref>` : ne pas toucher aux URL, titres d'ouvrages ou d'articles cités, auteurs, dates de publication.** Traduire seulement les mots de liaison (« consulté le » → « accessed », etc.). Garder `<ref name=...>` identiques.
3. **Liens internes** : `[[Cible|texte]]`. Pour chaque lien FR, normaliser le titre (underscores → espaces) et chercher dans `linkmap-<lang>.json` → `fr_to_target`. S'il existe, lier vers ce titre cible (avec texte affiché dans la langue cible). S'il n'existe pas, mettre le texte en clair, sans lien. Tu peux aussi lier vers un titre de `existing_target_titles` si le sens correspond exactement. N'invente aucun titre de page.
4. **Catégories**, une ligne en fin de page, selon la catégorie FR :
   - Intelligence artificielle → en `[[Category:Artificial intelligence]]`, es `[[Categoría:Inteligencia artificial]]`, de `[[Kategorie:Künstliche Intelligenz]]`, nl `[[Categorie:Kunstmatige intelligentie]]`
   - Concepts (et Infobésité, Digital Cleanup Day, Illectronisme, Dark Data, Données ROT) → en `[[Category:Concepts]]`, es `[[Categoría:Conceptos]]`, de `[[Kategorie:Konzepte]]`, nl `[[Categorie:Concepten]]`
   - Réemploi, Obsolescence Programmée → en `[[Category:Equipment life cycle]]`, es `[[Categoría:Ciclo de vida de los equipos]]`, de `[[Kategorie:Lebenszyklus der Geräte]]`, nl `[[Categorie:Levenscyclus van apparatuur]]`
5. **Pas de liens de langue** (`[[fr:...]]`, `[[en:...]]`…) : ils seront ajoutés ensuite par script. Supprime ceux de la source.
6. Termes anglais (GEO, AI slop, Shadow AI…) : garder le terme anglais en gras dans la première phrase, avec une traduction descriptive entre parenthèses si utile. Pour la fiche FR qui cite une traduction française (« reddition cognitive »), donner l'équivalent courant dans la langue cible, ou rien.
7. Contexte français (Insee, Sénat, ADEME, lois françaises) : garder les faits, préciser « en France » quand la phrase ne le dit pas.
8. Style : phrases claires, voix active, pas de tiret cadratin (—), pas d'adverbes de remplissage, pas de formules creuses. Guillemets de la langue cible (en “ ”, es « » ou “ ”, de „ “, nl ‘ ’ ou “ ”). Apostrophe typographique ’ autorisée.
9. Pages courtes FR (Prompt, Infobésité, Données ROT) : traduire telles quelles, ne pas allonger.
10. Ne modifie aucun autre fichier. Ne publie rien. Pas de git.

## Rendu

Liste des fichiers écrits, et pour chaque page les liens FR passés en texte simple faute d'équivalent. Signale tout doute de terminologie.
