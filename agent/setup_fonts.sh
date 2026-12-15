#!/bin/sh
# Downloads Cormorant Garamond + Jost into /tmp/pinfonts (npm registry).
set -e
mkdir -p /tmp/pinfonts && cd /tmp/pinfonts
npm pack @fontsource/cormorant-garamond@5.3.1 @fontsource/jost@5.3.1 --silent >/dev/null
for f in *.tgz; do tar xzf "$f"; rm -rf "${f%.tgz}"; mv package "${f%.tgz}"; done
ls /tmp/pinfonts
