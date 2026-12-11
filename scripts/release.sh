#!/usr/bin/env bash
# Run by .github/workflows/release.yml on main. For each package whose version has no
# release yet, build <Name>-<version>.zip (Thunderstore layout: manifest.json, icon.png and
# README.md at the top) and publish a release tagged <Name>-<version> with the zip and its
# manifest.json. The portal reads manifest.json, so it never has to open the zip.
# Releases are never changed after they exist: to change a package, raise its version.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/check.py --list | while read -r name version; do
  tag="$name-$version"
  if gh release view "$tag" >/dev/null 2>&1; then
    continue
  fi
  out="$RUNNER_TEMP/$tag"
  mkdir -p "$out"
  (cd "packages/$name" && zip -X -r -q "$out/$tag.zip" . -x '.*')
  cp "packages/$name/manifest.json" "$out/manifest.json"
  gh release create "$tag" "$out/$tag.zip" "$out/manifest.json" \
    --title "$name $version" --notes "$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8-sig"))["description"])' "packages/$name/manifest.json")"
  echo "released $tag"
done
