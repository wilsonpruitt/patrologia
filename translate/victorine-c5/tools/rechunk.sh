#!/bin/sh
# re-chunk 11082, restore volumes.json, and say which chunk BODIES changed against git HEAD+worktree copy
cd /Users/wilsonpruitt/patrologia; T=$(mktemp -d); cp src/latin/11082/0*.md $T/
node scripts/chunk-work.mjs 11082 --target 1300 --max 1600 > translate/victorine-c5/chunk-run.log 2>&1; grep -E "validation|FAIL|chunks →|matched" translate/victorine-c5/chunk-run.log
cp translate/victorine-bundle/volumes.bak.json.keep data/volumes.json; md5 -q data/volumes.json
for f in src/latin/11082/0*.md; do b=$(basename $f); diff -q <(sed '1,/^incipit/d' $T/$b) <(sed '1,/^incipit/d' $f) >/dev/null || echo "BODY DIFFERS $b"; done; ls src/latin/11082/0*.md | wc -l
