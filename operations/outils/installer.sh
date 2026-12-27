#!/usr/bin/env bash
# Installe publish.py et safe-edit.php sur rise, propriété de root. À lancer dans un
# Terminal, une fois, puis après chaque modification de l'un des deux fichiers.
# root contrôle les empreintes calculées sur le poste avant de mettre les fichiers en place.
set -euo pipefail
export TERM=xterm-256color
cd "$(dirname "$0")"
empreintes=$(shasum -a 256 publish.py safe-edit.php)
COPYFILE_DISABLE=1 tar cf - publish.py safe-edit.php | ssh rise 'mkdir -p ~/wiki-outils && tar xf - -C ~/wiki-outils'
ssh -t rise "sudo /bin/sh -c '
set -eu
PATH=/usr/sbin:/usr/bin:/sbin:/bin
t=\$(mktemp -d /root/wiki-publish.XXXXXX)
trap \"rm -rf \$t\" EXIT
cp \"\$1/publish.py\" \"\$1/safe-edit.php\" \"\$t/\"
cd \"\$t\"
echo \"$empreintes\" | sha256sum -c -
install -d -o root -g root -m 755 /usr/local/lib/wiki-publish
install -o root -g root -m 644 publish.py safe-edit.php /usr/local/lib/wiki-publish/
ls -ld /usr/local/lib/wiki-publish /usr/local/lib/wiki-publish/*
' sh \"\$HOME/wiki-outils\" && cd / && sudo -u www-data2 /usr/bin/python3 -I /usr/local/lib/wiki-publish/publish.py --essai"
