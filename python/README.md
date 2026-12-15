# crawlora-pokedata — PokeData API client for Python

Python client for Crawlora's hosted PokeData API. It exposes 18 API endpoints covering trading card and sealed product catalogs, sales history, statistics, and public portfolios. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-python-homepage); the package does not run a browser or scrape
PokeData locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
PokeData or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-python-pricing)

## Install

```sh
python -m pip install crawlora-pokedata
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_pokedata import PokeDataClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PokeDataClient(api_key=api_key) as client:
    result_1 = client.search(q='Charizard', limit=3)
    print(result_1)
    result_2 = client.tcgs()
    print(result_2)
```

The package also exports `Client` as an alias for `PokeDataClient`. Operation
methods are available directly in snake_case and through the `pokedata`
group. The async package client is `AsyncPokeDataClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_pokedata import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='Charizard', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/examples/python.py) for a complete usage example.

## Supported PokeData API endpoints

This package exposes every route below through direct snake_case methods and the `pokedata` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pokedata/card/sales` | `pokedata-card-sales` | Get a PokeData card's sold history |
| `GET` | `/pokedata/card/stats` | `pokedata-card-stats` | Get PokeData card price statistics |
| `GET` | `/pokedata/marketplace/listing` | `pokedata-marketplace-listing` | Get a PokeData marketplace listing |
| `GET` | `/pokedata/marketplace/search` | `pokedata-marketplace-search` | Search PokeData marketplace listings |
| `GET` | `/pokedata/portfolio` | `pokedata-portfolio` | Get a public PokeData portfolio's holdings |
| `GET` | `/pokedata/portfolio/value` | `pokedata-portfolio-value` | Get a public PokeData portfolio's daily value history |
| `GET` | `/pokedata/portfolios` | `pokedata-portfolios` | List or search PokeData's public portfolio showcase |
| `GET` | `/pokedata/product/sales` | `pokedata-product-sales` | Get a PokeData sealed product's sold history |
| `GET` | `/pokedata/product/stats` | `pokedata-product-stats` | Get PokeData sealed-product price statistics |
| `GET` | `/pokedata/products` | `pokedata-products` | List PokeData sealed products |
| `GET` | `/pokedata/products/facets` | `pokedata-products-facets` | Discover PokeData sealed-product filter values |
| `GET` | `/pokedata/search` | `pokedata-search` | Search PokeData cards or sealed products by keyword |
| `GET` | `/pokedata/set` | `pokedata-set` | Get a PokeData set |
| `GET` | `/pokedata/set/cards` | `pokedata-set-cards` | List a PokeData set's cards with prices |
| `GET` | `/pokedata/set/products` | `pokedata-set-products` | List a PokeData set's sealed products |
| `GET` | `/pokedata/sets` | `pokedata-sets` | List PokeData sets for a trading-card game |
| `GET` | `/pokedata/sources` | `pokedata-sources` | List PokeData price-source codes |
| `GET` | `/pokedata/tcgs` | `pokedata-tcgs` | List PokeData trading-card games |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
