# Fiches stratégiques : lot du 19 décembre 2026

Statut : publié et vérifié le 19 décembre 2026. Les révisions figurent dans `published.json` ; l'instantané `content/` contient ces pages dans leur version publiée.

## Choix des fiches

Six fiches retenues d'après l'audience Matomo du 19 juin au 19 décembre 2026, le nombre de liens entrants et le rôle de la fiche pour l'INR : Numérique Responsable (72 visiteurs, 51 liens entrants), 5R (49 visiteurs), Utile Utilisable Utilisé (49), Label NR (23), Institut du Numérique Responsable (22) et GR491 (18).

## Pages

- **FR, six pages modifiées** : Numérique Responsable (restructurée, chapeau, outils de l'INR, catégorie), 5R (chapeau sur l'adaptation au numérique de la règle zéro déchet), Utile Utilisable Utilisé (reprise, usage en démarche numérique responsable), Institut du Numérique Responsable (chapeau, chiffres du GR491 mis à jour : 61 recommandations et 516 critères, phrase sur le RGESN clarifiée, catégorie), Label NR (chapeau, catégorie), GR491 (liens de langue).
- **EN, quatre nouvelles pages** : 5R, Useful Usable Used, Sustainable IT Label, Institute for Sustainable IT ; GR491 reçoit les liens de langue.
- **ES, quatre nouvelles pages** : 5R, Útil Utilizable Utilizado, Sello TI Responsable, GR491 ; Instituto de TI Responsable reçoit les liens de langue, et deux liens rouges y sont corrigés.
- **DE, quatre nouvelles pages** : 5R, GR491, Label für verantwortungsvolle Digitalisierung, Institut für nachhaltige IT ; 3U est retraduite d'après la fiche française reprise.
- **NL, cinq nouvelles pages** : 5R, Nuttig Bruikbaar Gebruikt, Label Duurzame IT, GR491, Instituut voor Duurzame IT.

Les originaux des neuf pages modifiées sont dans `before/`.

## Contrôles

Avant publication, l'API de chaque wiki a prévisualisé les 26 pages : aucune erreur de parsing, aucun lien rouge, catégories existantes, quatre liens de langue par page. Les révisions de base correspondaient aux pages en ligne.

## Limites

- Les traductions EN, ES, DE et NL sont des traductions automatiques relues par contrôle des liens, des adresses et des références. Un locuteur natif doit les relire.
- Les titres étrangers du label et de l'institut sont descriptifs. Chaque fiche cite le nom français d'origine.
- Les deux images de la fiche Label NR n'existent que sur le wiki français : les versions traduites ne les reprennent pas.
- Les quatre traductions existantes de Numérique Responsable (Sustainable IT, TI Responsable, Verantwortungsvolle Digitalisierung, Duurzame IT) ne suivent pas encore la fiche française reprise.
- Un lien sans équivalent dans la langue cible devient du texte simple.

## Publication

Publication effectuée sur le serveur avec :

```sh
sudo python3 /home/ggallon/wiki-drafts/2026-12-19-strategiques/publish.py
```

Le mode `publish` de cette copie archivée est désactivé. Après publication, un export public de 596 pages a été vérifié et intégré à l'instantané.
