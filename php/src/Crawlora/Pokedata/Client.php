<?php

declare(strict_types=1);

namespace Crawlora\Pokedata;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'pokedata';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 18;
    public const OPERATION_IDS = ["pokedata-card-sales", "pokedata-card-stats", "pokedata-marketplace-listing", "pokedata-marketplace-search", "pokedata-portfolio", "pokedata-portfolio-value", "pokedata-portfolios", "pokedata-product-sales", "pokedata-product-stats", "pokedata-products", "pokedata-products-facets", "pokedata-search", "pokedata-set", "pokedata-set-cards", "pokedata-set-products", "pokedata-sets", "pokedata-sources", "pokedata-tcgs"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"pokedata-card-sales": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-card-sales", "method": "GET", "params": [{"description": "PokeData card ID", "in": "query", "name": "card_id", "required": true, "type": "integer", "x-example": 18079}, {"description": "Zero-based page, 0-1000; defaults to 0", "in": "query", "name": "page", "type": "integer", "x-example": 0}], "path": "/pokedata/card/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-card-stats": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-card-stats", "method": "GET", "params": [{"description": "Comma-separated PokeData card IDs, up to 50", "in": "query", "name": "card_ids", "required": true, "type": "string", "x-example": "18079,18080"}], "path": "/pokedata/card/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-marketplace-listing": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-marketplace-listing", "method": "GET", "params": [{"description": "Listing UUID", "in": "query", "name": "listing_id", "required": true, "type": "string", "x-example": "9cfa538c-e4b4-4520-8b38-50c93ca10352"}], "path": "/pokedata/marketplace/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-marketplace-search": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-marketplace-search", "method": "GET", "params": [{"description": "Search text, up to 200 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "charizard"}], "path": "/pokedata/marketplace/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-portfolio": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-portfolio", "method": "GET", "params": [{"description": "Portfolio id from pokedata-portfolios, or the full pokedata.io/u/<handle>/p/<portfolio_id> address", "in": "query", "name": "portfolio_id", "required": true, "type": "string", "x-example": "SuBoezskRp-Ue-UvO5vqMA"}], "path": "/pokedata/portfolio", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "portfolio_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-portfolio-value": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-portfolio-value", "method": "GET", "params": [{"description": "Portfolio id from pokedata-portfolios, or the full pokedata.io/u/<handle>/p/<portfolio_id> address", "in": "query", "name": "portfolio_id", "required": true, "type": "string", "x-example": "SuBoezskRp-Ue-UvO5vqMA"}], "path": "/pokedata/portfolio/value", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "portfolio_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-portfolios": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-portfolios", "method": "GET", "params": [{"description": "Search text over portfolio names, descriptions and handles, up to 200 characters; omit for the showcase list", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Ordering; defaults to featured", "enum": ["featured", "value", "views"], "in": "query", "name": "sort", "type": "string", "x-example": "views"}, {"description": "Page, from 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Portfolios per page, 1 to 100; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/pokedata/portfolios", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["featured", "value", "views"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-product-sales": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-product-sales", "method": "GET", "params": [{"description": "PokeData product ID", "in": "query", "name": "product_id", "required": true, "type": "integer", "x-example": 569}], "path": "/pokedata/product/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-product-stats": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-product-stats", "method": "GET", "params": [{"description": "Comma-separated PokeData product IDs, up to 50", "in": "query", "name": "product_ids", "required": true, "type": "string", "x-example": "569"}], "path": "/pokedata/product/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-products": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-products", "method": "GET", "params": [{"description": "Trading-card game; omit for every TCG", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string", "x-example": "Pokemon"}, {"description": "Product language", "enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"description": "Product type", "enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "type", "type": "string"}, {"description": "Release year, 1990-2100", "in": "query", "name": "year", "type": "integer", "x-example": 2025}, {"description": "Rows per page, 1-500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Zero-based offset; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/pokedata/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-products-facets": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-products-facets", "method": "GET", "params": [{"description": "Trading-card game; omit for every TCG", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}], "path": "/pokedata/products/facets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-search": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-search", "method": "GET", "params": [{"description": "Search text, up to 200 characters; empty browses", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Index to search; defaults to cards", "enum": ["cards", "products"], "in": "query", "name": "type", "type": "string"}, {"description": "Trading-card game filter", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"description": "Language filter", "enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"description": "PokeData set ID filter", "in": "query", "name": "set_id", "type": "integer", "x-example": 49}, {"description": "Cards only: secret rares (true) or not (false)", "enum": ["true", "false"], "in": "query", "name": "secret", "type": "string"}, {"description": "Products only: product type", "enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "product_type", "type": "string"}, {"description": "Products only: release year, 1990-2100", "in": "query", "name": "year", "type": "integer", "x-example": 2025}, {"description": "Sort order; defaults to relevance", "enum": ["relevance", "name_asc", "name_desc", "release_date_desc", "release_date_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page, 1-100; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-100; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/pokedata/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["cards", "products"], "in": "query", "name": "type", "type": "string"}, {"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "set_id", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "secret", "type": "string"}, {"enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"enum": ["relevance", "name_asc", "name_desc", "release_date_desc", "release_date_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-set": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-set", "method": "GET", "params": [{"description": "PokeData set ID from /pokedata/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 49}], "path": "/pokedata/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-set-cards": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-set-cards", "method": "GET", "params": [{"description": "PokeData set ID from /pokedata/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 49}, {"description": "Rows per page, 1-500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Zero-based offset; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/pokedata/set/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-set-products": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-set-products", "method": "GET", "params": [{"description": "PokeData set ID from /pokedata/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 49}], "path": "/pokedata/set/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-sets": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-sets", "method": "GET", "params": [{"description": "Trading-card game; defaults to Pokemon", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string", "x-example": "Pokemon"}, {"description": "Set language filter", "enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"description": "Exact series name from series_list (case-insensitive)", "in": "query", "name": "series", "type": "string", "x-example": "Scarlet & Violet"}, {"description": "Rows per page, 1-500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Zero-based offset; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/pokedata/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "series", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-sources": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-sources", "method": "GET", "params": [], "path": "/pokedata/sources", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pokedata-tcgs": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-tcgs", "method": "GET", "params": [], "path": "/pokedata/tcgs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-pokedata-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function card_sales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-card-sales", $params, $responseType);
    }
    public function card_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-card-stats", $params, $responseType);
    }
    public function marketplace_listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-marketplace-listing", $params, $responseType);
    }
    public function marketplace_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-marketplace-search", $params, $responseType);
    }
    public function portfolio(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-portfolio", $params, $responseType);
    }
    public function portfolio_value(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-portfolio-value", $params, $responseType);
    }
    public function portfolios(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-portfolios", $params, $responseType);
    }
    public function product_sales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-product-sales", $params, $responseType);
    }
    public function product_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-product-stats", $params, $responseType);
    }
    public function products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-products", $params, $responseType);
    }
    public function products_facets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-products-facets", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-search", $params, $responseType);
    }
    public function set(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-set", $params, $responseType);
    }
    public function set_cards(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-set-cards", $params, $responseType);
    }
    public function set_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-set-products", $params, $responseType);
    }
    public function sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-sets", $params, $responseType);
    }
    public function sources(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-sources", $params, $responseType);
    }
    public function tcgs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("pokedata-tcgs", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
