# Catégories françaises, liens de langue : lot du 19 décembre 2026

Statut : préparé et prévisualisé le 19 décembre 2026, non publié.

## Contenu

Neuf pages de catégorie du wiki français reçoivent les liens de langue vers la même catégorie des wikis EN, ES, DE et NL. Le texte de description ne change pas.

Le lot `2026-12-19-categories` a créé ces catégories dans les quatre autres langues, avec un lien vers la catégorie française. Sans le lien retour, les balises hreflang des pages de catégorie ne sont pas réciproques, et les moteurs les ignorent.

`Catégorie:Formation et sensibilisation` reste hors du lot : aucune autre langue n'a cette catégorie. `Catégorie:Accessibilité` ne reçoit que deux liens, vers EN et DE.

Les originaux sont dans `before/`.

## Contrôles

`python3 check.py` prévisualise les neuf pages par l'API publique : aucune erreur de parsing, aucun nouveau lien rouge, chaque lien de langue mène à une page existante. Les révisions de base correspondaient aux pages en ligne lors de la préparation.

## Publication

Sur le serveur :

```sh
sudo python3 /home/ggallon/wiki-drafts/2026-12-19-categories-fr/publish.py
```

Après publication : refaire un export public, vérifier ses empreintes, intégrer l'instantané, puis archiver le lot dans `operations/publication/`.
