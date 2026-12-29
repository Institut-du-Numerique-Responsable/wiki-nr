<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-blanc.svg">
    <img src="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-couleur.svg" alt="Institut du Numérique Responsable" width="300">
  </picture>
</p>

🇬🇧 [English version](README.en.md)

# Wiki du numérique responsable

[![Wiki en ligne](https://img.shields.io/badge/wiki-en%20ligne-0b6e4f?logo=wikipedia&logoColor=white)](https://fr.wiki.isit-europe.org/nr/Accueil)
[![527 articles](https://img.shields.io/badge/articles-527-0b6e4f)](#contenus)
[![Cinq langues : français, anglais, espagnol, allemand, néerlandais](https://img.shields.io/badge/langues-FR%20%C2%B7%20EN%20%C2%B7%20ES%20%C2%B7%20DE%20%C2%B7%20NL-0b6e4f)](#contenus)
[![Date du dernier instantané](https://img.shields.io/github/last-commit/Institut-du-Numerique-Responsable/wiki-nr?path=content&label=instantan%C3%A9&color=1d4ed8)](https://github.com/Institut-du-Numerique-Responsable/wiki-nr/commits/main/content)
[![Dernière version publiée](https://img.shields.io/github/v/release/Institut-du-Numerique-Responsable/wiki-nr?sort=semver&label=version&color=1d4ed8)](https://github.com/Institut-du-Numerique-Responsable/wiki-nr/releases/latest)
[![Licence CC0 1.0](https://img.shields.io/badge/licence-CC0%201.0-475569?logo=creativecommons&logoColor=white)](LICENSE)
[![Guide de contribution](https://img.shields.io/badge/contribuer-guide-8b5cf6)](#contribuer)

Ce dépôt publie les sources du [Wiki du numérique responsable](https://fr.wiki.isit-europe.org/nr/Accueil) de l’[Institut du Numérique Responsable](https://institutnr.org/) : 527 articles en français, anglais, espagnol, allemand et néerlandais, sous licence CC0 1.0.

Le wiki en ligne reste la référence éditoriale. Le dépôt en conserve un instantané, avec les outils d’export et les lots de publication archivés. Un push GitHub ne modifie pas le wiki : un mainteneur relit chaque contribution acceptée, puis la publie.

## Contenus

| Langue | Articles | Redirections | Catégories | Pages | Parcourir |
|---|---:|---:|---:|---:|---|
| Français | 254 | 133 | 10 | 397 | [index](content/fr/README.md) · [wiki](https://fr.wiki.isit-europe.org/nr/Accueil) |
| English | 93 | 5 | 9 | 107 | [index](content/en/README.md) · [wiki](https://en.wiki.isit-europe.org/nr/Sustainable_IT) |
| Español | 76 | 4 | 8 | 88 | [index](content/es/README.md) · [wiki](https://es.wiki.isit-europe.org/nr/TI_Responsable) |
| Deutsch | 63 | 8 | 9 | 80 | [index](content/de/README.md) · [wiki](https://de.wiki.isit-europe.org/nr/Green_IT) |
| Nederlands | 41 | 4 | 8 | 53 | [index](content/nl/README.md) · [wiki](https://nl.wiki.isit-europe.org/nr/Duurzame_IT) |
| **Total** | **527** | **154** | **44** | **725** | |

Instantané synchronisé avec le wiki en ligne le 27 décembre 2026 : un export public de 725 pages est identique à la copie suivie dans Git.

Chaque fiche est un fichier `content/<langue>/<titre>.wiki` qui contient le wikitexte original. Le nom du fichier reprend le titre de la page. Le script d’export remplace les caractères incompatibles avec les chemins et ajoute un identifiant en cas de collision.

`content/manifest.json` décrit chaque fichier : titre, URL publique, identifiant MediaWiki, numéro de révision, date de modification et empreinte SHA-256.

L’export couvre les articles, les redirections et les catégories. Il laisse de côté les historiques, les comptes, les médias binaires, les modèles et la configuration du serveur : il ne remplace pas une sauvegarde de MediaWiki.

## Contribuer

Un compte GitHub gratuit suffit. Les deux premières méthodes se font dans le navigateur, sans installation.

| Vous voulez… | Méthode |
|---|---|
| Signaler une erreur, un lien cassé ou une source datée | [Ouvrir une issue](docs/contribuer-via-github.md#1-signaler-un-problème-avec-une-issue) |
| Corriger une fiche, la traduire ou en proposer une nouvelle | [Modifier dans le navigateur](docs/contribuer-via-github.md#2-modifier-une-fiche-dans-le-navigateur) |
| Modifier les scripts d’export ou de contrôle | [Contribuer avec Git](docs/contribuer-via-github.md#3-contribuer-avec-git) |

Lisez les [règles de contribution](CONTRIBUTING.md) avant d’écrire : qualité des fiches, traductions, droits, conduite. Les [étiquettes](https://github.com/Institut-du-Numerique-Responsable/wiki-nr/labels) classent les issues par langue, type et statut.

## Vérifier et actualiser l’instantané

Les scripts demandent Python 3, sans dépendance ni secret : ils lisent le wiki par son API publique.

```sh
# Contrôler les empreintes de la copie suivie dans Git
python3 scripts/verify_snapshot.py content

# Exporter le wiki en ligne dans un nouveau répertoire, puis le contrôler
python3 scripts/export_public.py /tmp/wiki-nr-new-snapshot
python3 scripts/verify_snapshot.py /tmp/wiki-nr-new-snapshot
```

Choisissez un nouveau répertoire pour chaque export. Comparez les manifestes et les changements avant de remplacer l’instantané suivi dans Git. Un export interrompu est incomplet : ne l’intégrez pas.

## Structure du dépôt

```
wiki-nr/
├── content/            ← instantané des fiches `.wiki` par langue + manifest.json (empreintes SHA-256)
├── docs/               ← guides : contribution via GitHub, opérations, licence
├── drafts/             ← lots en attente de publication
├── operations/         ← outils de publication (outils/), lots archivés (publication/) et contrôles SEO (seo/)
├── scripts/            ← export public et vérification de l'instantané (Python 3, sans dépendance)
├── CONTRIBUTING.md     ← règles de contribution
├── LICENSE             ← texte de la licence CC0 1.0
└── .github/            ← formulaires d'issues et modèle de pull request
```

## Publication et exploitation

Mettre à jour GitHub et publier sur le wiki sont deux opérations distinctes. Le dépôt ne contient aucun workflow GitHub Actions : rien ne se déploie depuis GitHub.

Un mainteneur prépare chaque lot dans `drafts/`, le publie sur le wiki, puis l’archive dans `operations/publication/` avec ses outils de lecture. Le mode d’écriture des lots archivés est désactivé dans cette copie.

Les sitemaps des cinq langues se régénèrent toutes les heures. La [procédure d’exploitation](docs/operations.md) détaille les lots publiés, les contrôles SEO et les données à ne pas committer.

## Documentation

| Document | Contenu |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | Règles de contribution : qualité des fiches, traductions, droits, conduite |
| [docs/contribuer-via-github.md](docs/contribuer-via-github.md) | Guide pas à pas : issue, édition dans le navigateur, Git, étiquettes |
| [docs/operations.md](docs/operations.md) | État de l'instantané, lots de publication, SEO, données exclues |
| [docs/licensing.md](docs/licensing.md) | Licence CC0 1.0 et périmètre de réutilisation |

## Licence

L’INR diffuse les contenus du wiki sous **CC0 1.0 Universal** : [texte de la licence](LICENSE) et [périmètre de réutilisation](docs/licensing.md).

Les contenus gardent les références et le régime de réutilisation indiqués par le wiki et les sources citées. Ce dépôt ne concède aucun droit supplémentaire sur les rapports externes, les marques ou les illustrations.
