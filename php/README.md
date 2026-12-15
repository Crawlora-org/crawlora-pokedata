# Crawlora PokeData API client for PHP (`crawlora/pokedata`)

This PHP package calls Crawlora's hosted PokeData API at `https://api.crawlora.net/api/v1`. It exposes 18 endpoints covering trading card and sealed product catalogs, sales history, statistics, and public portfolios. It does not call or scrape PokeData directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-pricing)

## Install

```sh
composer require crawlora/pokedata
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Pokedata\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("pokedata-search", ['q' => 'Charizard', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 18 API operations.

## Supported PokeData API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-pokedata). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md).
