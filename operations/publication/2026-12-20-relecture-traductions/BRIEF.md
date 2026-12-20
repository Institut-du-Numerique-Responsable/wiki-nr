# Relecture des traductions publiées le 20 décembre 2026

L'utilisateur a repéré des défauts de traduction dans les fiches publiées. Tu fais la relecture d'un locuteur natif exigeant, fiche par fiche, en comparant à la source française.

- Source FR : `/Volumes/Ugreen/projects/inr/wiki-nr/content/fr/<Titre FR>.wiki` (correspondance des titres : `titles.json`, clé = titre FR).
- Fichier à corriger, sur place : `fix/<lang>/<Titre cible>.wiki` dans ce dossier. Ne touche pas à `before/`.

## À chercher et corriger

1. Contresens, faux-sens, omissions ou ajouts par rapport au FR. Chiffres, dates, noms et références doivent correspondre au FR.
2. Calques du français : syntaxe, prépositions, faux amis (ex. « actuellement » ≠ actually, « éventuel » ≠ eventual, « collectivité », « démarche », « sobriété » à rendre selon l'usage de la langue cible), registres, tournures non idiomatiques.
3. Mots ou passages restés en français hors titres de références et noms propres ; termes mal choisis ou incohérents d'une fiche à l'autre dans ta langue ; termes inventés présentés comme établis (préférer une description).
4. Terminologie du domaine : employer les termes usuels de la langue cible (ex. DE : Rechenzentrum, Barrierefreiheit, DSGVO, Ökodesign ; NL : datacenter, toegankelijkheid, AVG ; ES : centro de datos, accesibilidad, RGPD ; EN : data centre, accessibility, GDPR). Garder la cohérence avec les titres de pages existants (`linkmap-<lang>.json`, `existing_target_titles`).
5. Typographie de la langue cible : guillemets (en “ ”, de „ “, nl “ ” ou ‘ ’, es « » ou “ ”), espaces, majuscules des titres de section selon l'usage (EN : sentence case comme les fiches existantes), pas de tiret cadratin.
6. Titres de sections cohérents avec les fiches existantes de ta langue (regarde 2 ou 3 fiches dans `/Volumes/Ugreen/projects/inr/wiki-nr/content/<lang>/`).
7. Mise en forme wiki cassée (balises, listes, liens).

## Ne pas toucher

- Les URL, les `<ref name=...>`, les titres d'ouvrages et d'articles cités, les auteurs.
- Les cibles des liens internes `[[Cible|...]]` (tu peux changer le texte affiché), les catégories, les liens de langue en fin de page (`[[fr:...]]` etc.).
- N'ajoute aucun fait absent du FR. Ne publie rien, pas de git, ne modifie aucun autre fichier.

## Rendu (en français, court)

Par fiche : nombre de corrections et les 1 à 3 plus importantes (avant → après). Signale à part tout défaut que tu as vu dans la source FR elle-même, sans le corriger.
