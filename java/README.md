# Crawlora PokeData API client for Java

The official Java client for Crawlora's hosted PokeData API. It exposes 18 endpoints covering trading card and sealed product catalogs, sales history, statistics, and public portfolios. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-pokedata</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-console) to get an API key.

```java
import net.crawlora.pokedata.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "Charizard"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported PokeData API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pokedata/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-pokedata)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-java-api-docs)
