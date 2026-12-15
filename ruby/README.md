# Crawlora PokeData API client for Ruby (`crawlora-pokedata`)

This Ruby gem calls Crawlora's hosted PokeData API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering trading card and sealed product catalogs, sales history, statistics, and public portfolios; it does not call or scrape PokeData directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-pricing)

## Install

```ruby
gem "crawlora-pokedata"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/pokedata"

client = Crawlora::Pokedata::Client.new
result = client.request("pokedata-search", JSON.parse("{\"q\": \"Charizard\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 18 API operations.

```ruby
client = Crawlora::Pokedata::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported PokeData API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-pokedata) for account setup, the API operation reference, and release history.
