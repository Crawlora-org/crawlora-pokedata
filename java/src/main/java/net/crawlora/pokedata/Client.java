package net.crawlora.pokedata;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the PokeData endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 18;
    public static final List<String> OPERATION_IDS = List.of(
            "pokedata-card-sales",
            "pokedata-card-stats",
            "pokedata-marketplace-listing",
            "pokedata-marketplace-search",
            "pokedata-portfolio",
            "pokedata-portfolio-value",
            "pokedata-portfolios",
            "pokedata-product-sales",
            "pokedata-product-stats",
            "pokedata-products",
            "pokedata-products-facets",
            "pokedata-search",
            "pokedata-set",
            "pokedata-set-cards",
            "pokedata-set-products",
            "pokedata-sets",
            "pokedata-sources",
            "pokedata-tcgs"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("pokedata-card-sales", new Operation("pokedata-card-sales", "GET", "/pokedata/card/sales", Map.ofEntries(Map.entry("card_id", new Param("card_id", "query", true, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-card-stats", new Operation("pokedata-card-stats", "GET", "/pokedata/card/stats", Map.ofEntries(Map.entry("card_ids", new Param("card_ids", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-marketplace-listing", new Operation("pokedata-marketplace-listing", "GET", "/pokedata/marketplace/listing", Map.ofEntries(Map.entry("listing_id", new Param("listing_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-marketplace-search", new Operation("pokedata-marketplace-search", "GET", "/pokedata/marketplace/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-portfolio", new Operation("pokedata-portfolio", "GET", "/pokedata/portfolio", Map.ofEntries(Map.entry("portfolio_id", new Param("portfolio_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-portfolio-value", new Operation("pokedata-portfolio-value", "GET", "/pokedata/portfolio/value", Map.ofEntries(Map.entry("portfolio_id", new Param("portfolio_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-portfolios", new Operation("pokedata-portfolios", "GET", "/pokedata/portfolios", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("featured", "value", "views"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-product-sales", new Operation("pokedata-product-sales", "GET", "/pokedata/product/sales", Map.ofEntries(Map.entry("product_id", new Param("product_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-product-stats", new Operation("pokedata-product-stats", "GET", "/pokedata/product/stats", Map.ofEntries(Map.entry("product_ids", new Param("product_ids", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-products", new Operation("pokedata-products", "GET", "/pokedata/products", Map.ofEntries(Map.entry("tcg", new Param("tcg", "query", false, "string", List.of("Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("ENGLISH", "JAPANESE", "CHINESE"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-products-facets", new Operation("pokedata-products-facets", "GET", "/pokedata/products/facets", Map.ofEntries(Map.entry("tcg", new Param("tcg", "query", false, "string", List.of("Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"), "csv"))), List.of("application/json")));
        operations.put("pokedata-search", new Operation("pokedata-search", "GET", "/pokedata/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("cards", "products"), "csv")), Map.entry("tcg", new Param("tcg", "query", false, "string", List.of("Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("ENGLISH", "JAPANESE", "CHINESE"), "csv")), Map.entry("set_id", new Param("set_id", "query", false, "integer", List.of(), "csv")), Map.entry("secret", new Param("secret", "query", false, "string", List.of("true", "false"), "csv")), Map.entry("product_type", new Param("product_type", "query", false, "string", List.of("BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"), "csv")), Map.entry("year", new Param("year", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("relevance", "name_asc", "name_desc", "release_date_desc", "release_date_asc"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-set", new Operation("pokedata-set", "GET", "/pokedata/set", Map.ofEntries(Map.entry("set_id", new Param("set_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-set-cards", new Operation("pokedata-set-cards", "GET", "/pokedata/set/cards", Map.ofEntries(Map.entry("set_id", new Param("set_id", "query", true, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-set-products", new Operation("pokedata-set-products", "GET", "/pokedata/set/products", Map.ofEntries(Map.entry("set_id", new Param("set_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-sets", new Operation("pokedata-sets", "GET", "/pokedata/sets", Map.ofEntries(Map.entry("tcg", new Param("tcg", "query", false, "string", List.of("Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("ENGLISH", "JAPANESE", "CHINESE"), "csv")), Map.entry("series", new Param("series", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("pokedata-sources", new Operation("pokedata-sources", "GET", "/pokedata/sources", Map.of(), List.of("application/json")));
        operations.put("pokedata-tcgs", new Operation("pokedata-tcgs", "GET", "/pokedata/tcgs", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown PokeData operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object cardSales(Map<String, ?> params) { return request("pokedata-card-sales", params); }
    public Object cardStats(Map<String, ?> params) { return request("pokedata-card-stats", params); }
    public Object marketplaceListing(Map<String, ?> params) { return request("pokedata-marketplace-listing", params); }
    public Object marketplaceSearch(Map<String, ?> params) { return request("pokedata-marketplace-search", params); }
    public Object portfolio(Map<String, ?> params) { return request("pokedata-portfolio", params); }
    public Object portfolioValue(Map<String, ?> params) { return request("pokedata-portfolio-value", params); }
    public Object portfolios(Map<String, ?> params) { return request("pokedata-portfolios", params); }
    public Object productSales(Map<String, ?> params) { return request("pokedata-product-sales", params); }
    public Object productStats(Map<String, ?> params) { return request("pokedata-product-stats", params); }
    public Object products(Map<String, ?> params) { return request("pokedata-products", params); }
    public Object productsFacets(Map<String, ?> params) { return request("pokedata-products-facets", params); }
    public Object search(Map<String, ?> params) { return request("pokedata-search", params); }
    public Object set(Map<String, ?> params) { return request("pokedata-set", params); }
    public Object setCards(Map<String, ?> params) { return request("pokedata-set-cards", params); }
    public Object setProducts(Map<String, ?> params) { return request("pokedata-set-products", params); }
    public Object sets(Map<String, ?> params) { return request("pokedata-sets", params); }
    public Object sources(Map<String, ?> params) { return request("pokedata-sources", params); }
    public Object tcgs(Map<String, ?> params) { return request("pokedata-tcgs", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
