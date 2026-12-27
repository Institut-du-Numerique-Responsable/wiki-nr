#!/usr/bin/env bash
# Copie le lot sur rise et le publie. À lancer dans un Terminal : code TOTP, puis mot de passe sudo.
set -euo pipefail
export TERM=xterm-256color
cd "$(dirname "$0")"
lot=wiki-drafts/$(basename "$PWD")
COPYFILE_DISABLE=1 tar cf - check.py publish.py safe-edit.php publication.json fr en de es | ssh rise "mkdir -p ~/$lot && tar xf - -C ~/$lot"
ssh -t rise "sudo python3 ~/$lot/publish.py"
