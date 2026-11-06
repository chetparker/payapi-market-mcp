#!/usr/bin/env bash
# Search the PayAPI Market catalogue over plain HTTP. Free, no key.
# Usage: ./search.sh "sanctions screening"
set -euo pipefail
q="${1:-weather}"
curl -sG "https://payapi.market/agent/search" --data-urlencode "q=${q}" --data-urlencode "limit=5"
