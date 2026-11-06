"""Find a settlement-verified x402 API on PayAPI Market. Free, no key.

python search.py "uk property"
"""
import json
import sys
import urllib.parse
import urllib.request

query = sys.argv[1] if len(sys.argv) > 1 else "weather"
url = "https://payapi.market/agent/search?" + urllib.parse.urlencode({"q": query, "limit": 5})
with urllib.request.urlopen(url) as resp:
    data = json.load(resp)

for api in data["results"]:
    receipts = [r["receipt_url"] for r in api.get("verified_routes", []) if r.get("receipt_url")]
    print(f'{api["name"]}  ${api["price_min"]}-${api["price_max"]} USDC')
    print(f'  call: {api["base_url"]}')
    if receipts:
        print(f'  receipt: {receipts[0]}')
