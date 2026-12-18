#!/bin/bash
# Run as root on rise: sudo -n bash -s < deploy.sh  (robots files sent beforehand to /tmp/robots-apres/)
set -euo pipefail
TS=20261218
W=/applis/wiki/www
B=/root/seo-$TS
mkdir -p "$B"

# ---- Point 3 : robots.txt des wikis
for l in fr en de nl es; do
  cp "$W/robots_$l.txt" "$B/robots_$l.txt"
  cmp "$W/robots_$l.txt" "$B/robots_$l.txt"
done
for l in fr en de nl es; do
  install -o www-data2 -g inr-wiki -m 644 "/tmp/robots-apres/robots_$l.txt" "$W/robots_$l.txt"
  cmp "/tmp/robots-apres/robots_$l.txt" "$W/robots_$l.txt"
done
rm -rf /tmp/robots-apres
echo "ROBOTS OK"

# ---- Point 4 : wiki.default actif dans sites-available, lien dans sites-enabled
A=/etc/nginx/sites-available/wiki.default
E=/etc/nginx/sites-enabled/wiki.default
[ -L "$E" ] && { echo "deja un lien"; exit 0; }
nginx -T 2>/dev/null | md5sum > "$B/nginxT.avant"
cp "$A" "$B/wiki.default.available-perime"
cp "$E" "$B/wiki.default.enabled"
cmp "$E" "$B/wiki.default.enabled"
cp "$E" "$A"
cmp "$E" "$A"
ln -sfn ../sites-available/wiki.default "$E"
if ! nginx -t 2>/dev/null; then
  rm -f "$E"; cp "$B/wiki.default.enabled" "$E"; echo "ROLLBACK nginx -t"; exit 1
fi
nginx -T 2>/dev/null | md5sum > "$B/nginxT.apres"
if ! cmp -s "$B/nginxT.avant" "$B/nginxT.apres"; then
  rm -f "$E"; cp "$B/wiki.default.enabled" "$E"; echo "ROLLBACK config differente"; exit 1
fi
systemctl reload nginx
ls -la "$E"
echo "NGINX OK, sauvegardes dans $B"
