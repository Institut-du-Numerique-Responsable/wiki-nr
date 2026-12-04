# Fiche Dark Data reprise : lot du 4 décembre 2026

Statut : publié et vérifié le 4 décembre 2026. Les révisions figurent dans `published.json` ; l’instantané `content/` contient ces pages dans leur version publiée.

Pages :

- **FR** : Dark Data (révision 956), modifiée à partir de la révision 413, conservée dans `before/`.

La fiche distingue les dark data, de valeur inconnue, des données ROT (redondantes, obsolètes, triviales) et des données de mauvaise qualité, dans un tableau. Elle explique pourquoi les dark data comptent dans une démarche de sobriété et détaille leurs coûts indirects : stockage, sauvegardes, migrations, sécurité, conformité. Les sources disparues (Veritas, lebigdata) sont remplacées par des copies archivées et par la CNIL. Les chiffres de l’enquête Veritas de 2016 sont présentés comme déclaratifs.

Avant publication, l’API du wiki a prévisualisé chaque page : aucune erreur de parsing, aucun lien rouge. Les URL citées répondaient.

Publication effectuée sur le serveur avec :

```sh
sudo python3 /home/ggallon/wiki-drafts/2026-12-04-dark-data/publish.py
```

Le mode `publish` de cette copie archivée est désactivé.
