<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-blanc.svg">
    <img src="https://raw.githubusercontent.com/Institut-du-Numerique-Responsable/.github/main/profile/assets/inr-logo-horizontal-couleur.svg" alt="Institut du Numérique Responsable" width="300">
  </picture>
</p>

🇫🇷 [Lire en français](README.md)

# Sustainable IT Wiki

[![Wiki online](https://img.shields.io/badge/wiki-online-0b6e4f?logo=wikipedia&logoColor=white)](https://fr.wiki.isit-europe.org/nr/Accueil)
[![527 articles](https://img.shields.io/badge/articles-527-0b6e4f)](#contents)
[![Five languages: French, English, Spanish, German, Dutch](https://img.shields.io/badge/languages-FR%20%C2%B7%20EN%20%C2%B7%20ES%20%C2%B7%20DE%20%C2%B7%20NL-0b6e4f)](#contents)
[![Date of the latest snapshot](https://img.shields.io/github/last-commit/Institut-du-Numerique-Responsable/wiki-nr?path=content&label=snapshot&color=1d4ed8)](https://github.com/Institut-du-Numerique-Responsable/wiki-nr/commits/main/content)
[![Latest published version](https://img.shields.io/github/v/release/Institut-du-Numerique-Responsable/wiki-nr?sort=semver&label=version&color=1d4ed8)](https://github.com/Institut-du-Numerique-Responsable/wiki-nr/releases/latest)
[![CC0 1.0 licence](https://img.shields.io/badge/licence-CC0%201.0-475569?logo=creativecommons&logoColor=white)](LICENSE)
[![Contribution guide](https://img.shields.io/badge/contribute-guide-8b5cf6)](#contribute)

This repository publishes the sources of the [Sustainable IT Wiki](https://fr.wiki.isit-europe.org/nr/Accueil) of the [Institut du Numérique Responsable](https://institutnr.org/) (INR): 527 articles in French, English, Spanish, German and Dutch, under the CC0 1.0 licence.

The online wiki remains the editorial reference. The repository keeps a snapshot of it, with the export tools and the archived publication batches. A GitHub push does not change the wiki: a maintainer reviews each accepted contribution, then publishes it.

## Contents

| Language | Articles | Redirects | Categories | Pages | Browse |
|---|---:|---:|---:|---:|---|
| Français | 254 | 133 | 10 | 397 | [index](content/fr/README.md) · [wiki](https://fr.wiki.isit-europe.org/nr/Accueil) |
| English | 93 | 5 | 9 | 107 | [index](content/en/README.md) · [wiki](https://en.wiki.isit-europe.org/nr/Sustainable_IT) |
| Español | 76 | 4 | 8 | 88 | [index](content/es/README.md) · [wiki](https://es.wiki.isit-europe.org/nr/TI_Responsable) |
| Deutsch | 63 | 8 | 9 | 80 | [index](content/de/README.md) · [wiki](https://de.wiki.isit-europe.org/nr/Green_IT) |
| Nederlands | 41 | 4 | 8 | 53 | [index](content/nl/README.md) · [wiki](https://nl.wiki.isit-europe.org/nr/Duurzame_IT) |
| **Total** | **527** | **154** | **44** | **725** | |

Snapshot synchronised with the online wiki on 27 December 2026: a public export of 725 pages is identical to the copy tracked in Git.

Each entry is a `content/<langue>/<titre>.wiki` file that contains the original wikitext. The file name repeats the page title. The export script replaces characters that paths do not support and adds an identifier in case of a collision.

`content/manifest.json` describes each file: title, public URL, MediaWiki identifier, revision number, modification date and SHA-256 hash.

The export covers articles, redirects and categories. It leaves out histories, accounts, binary media, templates and the server configuration: it does not replace a MediaWiki backup.

## Contribute

A free GitHub account is enough. The first two methods work in the browser, with nothing to install.

| You want to… | Method |
|---|---|
| Report an error, a broken link or an outdated source | [Open an issue](docs/contribuer-via-github.md#1-signaler-un-problème-avec-une-issue) |
| Correct an entry, translate it or propose a new one | [Edit in the browser](docs/contribuer-via-github.md#2-modifier-une-fiche-dans-le-navigateur) |
| Modify the export or check scripts | [Contribute with Git](docs/contribuer-via-github.md#3-contribuer-avec-git) |

Read the [contribution rules](CONTRIBUTING.md) before you write: quality of entries, translations, rights, conduct. The [labels](https://github.com/Institut-du-Numerique-Responsable/wiki-nr/labels) sort issues by language, type and status.

## Check and update the snapshot

The scripts require Python 3, with no dependencies or secrets: they read the wiki through its public API.

```sh
# Check the hashes of the copy tracked in Git
python3 scripts/verify_snapshot.py content

# Export the online wiki to a new directory, then check it
python3 scripts/export_public.py /tmp/wiki-nr-new-snapshot
python3 scripts/verify_snapshot.py /tmp/wiki-nr-new-snapshot
```

Choose a new directory for each export. Compare the manifests and the changes before you replace the snapshot tracked in Git. An interrupted export is incomplete: do not merge it.

## Repository structure

```
wiki-nr/
├── content/            ← snapshot of the `.wiki` entries by language + manifest.json (SHA-256 hashes)
├── docs/               ← guides: contributing via GitHub, operations, licence
├── drafts/             ← batches awaiting publication
├── operations/         ← publication tools (outils/), archived batches (publication/) and SEO checks (seo/)
├── scripts/            ← public export and snapshot verification (Python 3, no dependencies)
├── CONTRIBUTING.md     ← contribution rules
├── LICENSE             ← text of the CC0 1.0 licence
└── .github/            ← issue forms and pull request template
```

## Publication and operations

Updating GitHub and publishing on the wiki are two separate operations. The repository contains no GitHub Actions workflow: nothing deploys from GitHub.

A maintainer prepares each batch in `drafts/`, publishes it on the wiki, then archives it in `operations/publication/` with its read tools. The write mode of the archived batches is disabled in this copy.

The sitemaps of the five languages regenerate every hour. The [operating procedure](docs/operations.md) details the published batches, the SEO checks and the data you must not commit.

## Documentation

| Document | Content |
|---|---|
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution rules: quality of entries, translations, rights, conduct |
| [docs/contribuer-via-github.md](docs/contribuer-via-github.md) | Step-by-step guide: issues, editing in the browser, Git, labels |
| [docs/operations.md](docs/operations.md) | State of the snapshot, publication batches, SEO, excluded data |
| [docs/licensing.md](docs/licensing.md) | CC0 1.0 licence and scope of reuse |

## Licence

The INR distributes the contents of the wiki under **CC0 1.0 Universal**: [licence text](LICENSE) and [scope of reuse](docs/licensing.md).

The contents keep the references and the reuse terms stated by the wiki and the cited sources. This repository grants no additional rights over external reports, trademarks or illustrations.
