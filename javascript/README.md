# @crawlora-org/pokedata — PokeData API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted PokeData API.
It exposes 18 API endpoints for trading card and sealed product catalogs, sales history, statistics, and public portfolios through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-javascript-homepage). It does not run a browser or scrape PokeData locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by PokeData or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-javascript-pricing)

## Install

```sh
npm install @crawlora-org/pokedata
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { PokeDataClient } from "@crawlora-org/pokedata";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new PokeDataClient({ apiKey });
const result1 = await client.search({ q: "Charizard", limit: 3 });
console.log(result1);
const result2 = await client.tcgs({});
console.log(result2);
```

The client also exports `Client` as an alias for `PokeDataClient`. Operation
methods are available directly in camelCase and through the `pokedata`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported PokeData API endpoints

This package exposes each route below as a direct method and through the `pokedata` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
