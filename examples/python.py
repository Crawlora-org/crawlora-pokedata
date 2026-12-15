import os

from crawlora_pokedata import PokeDataClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PokeDataClient(api_key=api_key) as client:
    search = client.search(q='Charizard', limit=3)
    print('search', search)
    tcgs = client.tcgs()
    print('tcgs', tcgs)
