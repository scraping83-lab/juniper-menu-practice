#!/usr/bin/env bash
# Publish site/index.html to the gh-pages branch. No argument = the live page, an argument = a subfolder (staging).
set -euo pipefail
SUB="${1:-.}"
URL="https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
rm -rf /tmp/pages
if git ls-remote --exit-code --heads "$URL" gh-pages >/dev/null 2>&1; then
  git clone -q --depth 1 --branch gh-pages "$URL" /tmp/pages
else
  git init -q /tmp/pages
  git -C /tmp/pages checkout -q -b gh-pages
  git -C /tmp/pages remote add origin "$URL"
fi
mkdir -p "/tmp/pages/$SUB"
cp site/index.html "/tmp/pages/$SUB/index.html"
touch /tmp/pages/.nojekyll
cd /tmp/pages
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git add -A
git commit -q -m "Publish ${SUB}" || echo "nothing to publish"
git push -q origin HEAD:gh-pages
echo "Published to ${SUB}"
