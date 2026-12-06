#!/usr/bin/env bash
# Full production build: Hugo site, then the Pagefind search index into public/pagefind/.
set -euo pipefail
cd "$(dirname "$0")/.."
hugo --minify --cleanDestinationDir
npx -y pagefind --site public
