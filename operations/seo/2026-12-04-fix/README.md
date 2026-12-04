# Correction SEO du 4 décembre 2026

Correctif déployé sur OVH Rise : Description2 0.4.1 renvoyait le texte sérialisé par RemexHTML sans décoder ses entités. MediaWiki les échappait ensuite dans l'attribut meta description. Le provider renvoie désormais du texte décodé une seule fois ; MediaWiki reste responsable de l'échappement HTML final.

## Fichiers

- `description.patch` : modification ciblée du provider Remex de Description2.
- `test-description.php` : test du vrai provider avec les dépendances serveur. Échec reproduit avant correction, quatre cas réussis après correction.
- `deploy.py` : trace du déploiement ponctuel avec empreinte de précondition, sauvegarde et remplacement atomique. Refuse une nouvelle exécution sur le fichier corrigé.
- `refresh.py` : purge des caches de rendu des articles publics, puis exécution des générateurs existants de sitemaps et llms.txt. Exécution serveur sous `www-data2`. Ne modifie pas le contenu éditorial.
- `audit.py` : contrôles publics en lecture seule ; prend le chemin du rapport JSON en argument. La borne des modifications est fixée au 4 décembre 2026 pour cet audit.

Sauvegarde serveur protégée : `/root/wiki-seo-20261204/RemexDescriptionProvider.php`. Préparation : `/home/ggallon/wiki-seo-20261204/`. Aucun LocalSettings.php ni secret copié dans le dépôt.

Le correctif touche un fichier d'extension : lors d'une mise à jour de Description2, vérifier si l'amont corrige le défaut, puis rejouer le test avant de conserver ou retirer le patch. La revue indépendante du correctif n'a trouvé aucun problème matériel.

Les tâches planifiées restent horaires pour les sitemaps et quotidiennes pour llms.txt. Après un gros lot de publications, actualiser les deux fichiers immédiatement :

```sh
sudo -u www-data2 /usr/local/bin/wiki-refresh-sitemaps
sudo -u www-data2 /usr/local/bin/wiki-generate-llms
```

La purge globale du cache n'est nécessaire ici que pour remplacer les descriptions déjà mises en cache ; elle n'est pas nécessaire après chaque publication ordinaire.
