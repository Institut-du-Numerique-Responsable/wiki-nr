#!/bin/bash
# Applique les corrections SEO du 19 décembre 2026. À lancer avec sudo sur le serveur du wiki.
set -euo pipefail
cd "$(dirname "$0")"
python3 publish.py
python3 hreflang-categories.py
sudo -u www-data2 /usr/local/bin/wiki-refresh-sitemaps
sudo -u www-data2 /usr/local/bin/wiki-generate-llms
echo "Corrections SEO appliquées."
