# Corrections SEO : lot du 19 décembre 2026

Statut : appliqué et vérifié le 19 décembre 2026. Les révisions figurent dans `published.json` ; l'instantané `content/` contient ces pages dans leur version publiée.

## Corrections

1. **Liens de langue des catégories françaises.** Neuf pages de catégorie du wiki français reçoivent les liens vers la même catégorie des wikis EN, ES, DE et NL. Sans ce lien retour, les hreflang des pages de catégorie ne sont pas réciproques et les moteurs les ignorent. `Catégorie:Formation et sensibilisation` n'a pas d'équivalent ; `Catégorie:Accessibilité` n'en a qu'en anglais et en allemand.
2. **Compteurs des pages d'accueil.** Les cinq pages annonçaient 199 articles en français, 47 en anglais, 16 en espagnol, 20 en allemand et 7 en néerlandais. Les pages EN, ES, DE et NL affichent maintenant `{{NUMBEROFARTICLES}}`, que MediaWiki calcule. La page française garde un nombre saisi (244, au 19 décembre 2026) : le compteur de MediaWiki y renvoie 139.
3. **hreflang des pages de catégorie.** `hreflang-categories.py` étend aux catégories le lien hreflang de la langue courante, que le hook de `LocalSettings.php` réservait aux articles. Le script sauvegarde le fichier dans `/root/seo-20261219/`, contrôle la syntaxe PHP, puis vérifie une catégorie et la page d'accueil de chaque langue. En cas d'échec, il restaure la sauvegarde.
4. **Sitemaps et `llms.txt`.** Les deux générateurs tournent en fin de script. `llms.txt` omettait les 23 pages créées le 19 décembre.

## Contrôles

`python3 check.py` prévisualise les 14 pages par l'API publique : aucune erreur de parsing, aucun nouveau lien rouge, chaque lien de langue mène à une page existante. Les révisions de base correspondaient aux pages en ligne lors de la préparation.

## Application

Application effectuée sur le serveur avec :

```sh
sudo /home/ggallon/wiki-drafts/2026-12-19-seo/appliquer.sh
```

Cette copie archivée ne s'exécute plus : `publish.py` et `hreflang-categories.py` sont désactivés.

Après application : les 14 pages en ligne sont identiques au lot, une page de catégorie de chaque langue déclare cinq hreflang dont le sien, les pages d'accueil affichent 83, 59, 43 et 20 articles, `llms.txt` liste tous les articles des cinq langues, et `operations/seo/verify.py` passe. Un export public de 629 pages a été vérifié et intégré à l'instantané.

## Reste à faire

- Aucun. Le correctif `operations/seo/2026-12-19-categories/deploy.py` a ajouté `x-default`, l'image de partage et le JSON-LD `CollectionPage` aux pages de catégorie.
