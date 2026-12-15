# PokeData API endpoint reference and client usage

This reference lists all 18 public PokeData API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/pokedata`, `crawlora-pokedata`, and `crawlora-pokedata` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape PokeData locally; Crawlora is independent from and not endorsed by PokeData or its owners.

The package tracks the public API contract revision `sha256:7ac18ef49c22f0b3d7bac2d2c011e47095fbd366da2abc4024715316f76ceeaa` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `pokedata`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `cardSales` | `card_sales` | `pokedata.card_sales` | `GET /pokedata/card/sales` | `card_id` (query, required), `page` (query, optional) | Get a PokeData card's sold history |
| `cardStats` | `card_stats` | `pokedata.card_stats` | `GET /pokedata/card/stats` | `card_ids` (query, required) | Get PokeData card price statistics |
| `marketplaceListing` | `marketplace_listing` | `pokedata.marketplace_listing` | `GET /pokedata/marketplace/listing` | `listing_id` (query, required) | Get a PokeData marketplace listing |
| `marketplaceSearch` | `marketplace_search` | `pokedata.marketplace_search` | `GET /pokedata/marketplace/search` | `q` (query, required) | Search PokeData marketplace listings |
| `portfolio` | `portfolio` | `pokedata.portfolio` | `GET /pokedata/portfolio` | `portfolio_id` (query, required) | Get a public PokeData portfolio's holdings |
| `portfolios` | `portfolios` | `pokedata.portfolios` | `GET /pokedata/portfolios` | `q` (query, optional), `sort` (query, optional; values: `featured`, `value`, `views`), `page` (query, optional), `limit` (query, optional) | List or search PokeData's public portfolio showcase |
| `portfolioValue` | `portfolio_value` | `pokedata.portfolio_value` | `GET /pokedata/portfolio/value` | `portfolio_id` (query, required) | Get a public PokeData portfolio's daily value history |
| `products` | `products` | `pokedata.products` | `GET /pokedata/products` | `tcg` (query, optional; values: `Pokemon`, `Magic the Gathering`, `Yugioh`, `One Piece`, `Digimon Card Game`, `Flesh and Blood`, `Union Arena`, `MetaZoo`, `Lorcana`, `Dragon Ball Super Fusion World`, `Gundam Card Game`, `Star Wars Unlimited`, `Sorcery Contested Realm`, `Dragon Ball Z TCG`, `Grand Archive`), `language` (query, optional; values: `ENGLISH`, `JAPANESE`, `CHINESE`), `type` (query, optional; values: `BATTLEBOX`, `BLISTERPACK`, `BOOSTERBOX`, `BOOSTERPACK`, `COLLECTIONBOX`, `COLLECTIONCHEST`, `DECK`, `DECKBUILDBOX`, `ELITETRAINERBOX`, `JUMBOPACK`, `LIMITEDSET`, `MISCELLANEOUS`, `PINCOLLECTION`, `PREMIUMTRAINERBOX`, `SHEET`, `SPECIALBOX`, `SPECIALPACK`, `SPECIALSET`, `STARTERSET`, `STARTPACK`, `TIN`, `TRAINERCARDCOLLECTION`), `year` (query, optional), `limit` (query, optional), `offset` (query, optional) | List PokeData sealed products |
| `productSales` | `product_sales` | `pokedata.product_sales` | `GET /pokedata/product/sales` | `product_id` (query, required) | Get a PokeData sealed product's sold history |
| `productsFacets` | `products_facets` | `pokedata.products_facets` | `GET /pokedata/products/facets` | `tcg` (query, optional; values: `Pokemon`, `Magic the Gathering`, `Yugioh`, `One Piece`, `Digimon Card Game`, `Flesh and Blood`, `Union Arena`, `MetaZoo`, `Lorcana`, `Dragon Ball Super Fusion World`, `Gundam Card Game`, `Star Wars Unlimited`, `Sorcery Contested Realm`, `Dragon Ball Z TCG`, `Grand Archive`) | Discover PokeData sealed-product filter values |
| `productStats` | `product_stats` | `pokedata.product_stats` | `GET /pokedata/product/stats` | `product_ids` (query, required) | Get PokeData sealed-product price statistics |
| `search` | `search` | `pokedata.search` | `GET /pokedata/search` | `q` (query, optional), `type` (query, optional; values: `cards`, `products`), `tcg` (query, optional; values: `Pokemon`, `Magic the Gathering`, `Yugioh`, `One Piece`, `Digimon Card Game`, `Flesh and Blood`, `Union Arena`, `MetaZoo`, `Lorcana`, `Dragon Ball Super Fusion World`, `Gundam Card Game`, `Star Wars Unlimited`, `Sorcery Contested Realm`, `Dragon Ball Z TCG`, `Grand Archive`), `language` (query, optional; values: `ENGLISH`, `JAPANESE`, `CHINESE`), `set_id` (query, optional), `secret` (query, optional; values: `true`, `false`), `product_type` (query, optional; values: `BATTLEBOX`, `BLISTERPACK`, `BOOSTERBOX`, `BOOSTERPACK`, `COLLECTIONBOX`, `COLLECTIONCHEST`, `DECK`, `DECKBUILDBOX`, `ELITETRAINERBOX`, `JUMBOPACK`, `LIMITEDSET`, `MISCELLANEOUS`, `PINCOLLECTION`, `PREMIUMTRAINERBOX`, `SHEET`, `SPECIALBOX`, `SPECIALPACK`, `SPECIALSET`, `STARTERSET`, `STARTPACK`, `TIN`, `TRAINERCARDCOLLECTION`), `year` (query, optional), `sort` (query, optional; values: `relevance`, `name_asc`, `name_desc`, `release_date_desc`, `release_date_asc`), `page` (query, optional), `limit` (query, optional) | Search PokeData cards or sealed products by keyword |
| `set` | `set` | `pokedata.set` | `GET /pokedata/set` | `set_id` (query, required) | Get a PokeData set |
| `setCards` | `set_cards` | `pokedata.set_cards` | `GET /pokedata/set/cards` | `set_id` (query, required), `limit` (query, optional), `offset` (query, optional) | List a PokeData set's cards with prices |
| `setProducts` | `set_products` | `pokedata.set_products` | `GET /pokedata/set/products` | `set_id` (query, required) | List a PokeData set's sealed products |
| `sets` | `sets` | `pokedata.sets` | `GET /pokedata/sets` | `tcg` (query, optional; values: `Pokemon`, `Magic the Gathering`, `Yugioh`, `One Piece`, `Digimon Card Game`, `Flesh and Blood`, `Union Arena`, `MetaZoo`, `Lorcana`, `Dragon Ball Super Fusion World`, `Gundam Card Game`, `Star Wars Unlimited`, `Sorcery Contested Realm`, `Dragon Ball Z TCG`, `Grand Archive`), `language` (query, optional; values: `ENGLISH`, `JAPANESE`, `CHINESE`), `series` (query, optional), `limit` (query, optional), `offset` (query, optional) | List PokeData sets for a trading-card game |
| `sources` | `sources` | `pokedata.sources` | `GET /pokedata/sources` | — | List PokeData price-source codes |
| `tcgs` | `tcgs` | `pokedata.tcgs` | `GET /pokedata/tcgs` | — | List PokeData trading-card games |

## Client forms

- JavaScript: import `PokeDataClient` (also exported as `Client`) from `@crawlora-org/pokedata`; use `new PokeDataClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PokeDataClient` (also exported as `Client`) from `crawlora_pokedata`; use `with PokeDataClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPokeDataClient`, used with `async with` and `await`.
- Rust: add `crawlora-pokedata` with Cargo; import `Client` and the generated operation parameter struct, then call `client.pokedata.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
