require "json"
require "net/http"
require "uri"

module Crawlora
  module Pokedata
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"pokedata-card-sales": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-card-sales", "method": "GET", "params": [{"description": "PokeData card ID", "in": "query", "name": "card_id", "required": true, "type": "integer", "x-example": 18079}, {"description": "Zero-based page, 0-1000; defaults to 0", "in": "query", "name": "page", "type": "integer", "x-example": 0}], "path": "/pokedata/card/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_id", "required": true, "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-card-stats": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-card-stats", "method": "GET", "params": [{"description": "Comma-separated PokeData card IDs, up to 50", "in": "query", "name": "card_ids", "required": true, "type": "string", "x-example": "18079,18080"}], "path": "/pokedata/card/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "card_ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-marketplace-listing": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-marketplace-listing", "method": "GET", "params": [{"description": "Listing UUID", "in": "query", "name": "listing_id", "required": true, "type": "string", "x-example": "9cfa538c-e4b4-4520-8b38-50c93ca10352"}], "path": "/pokedata/marketplace/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "listing_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-marketplace-search": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-marketplace-search", "method": "GET", "params": [{"description": "Search text, up to 200 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "charizard"}], "path": "/pokedata/marketplace/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-portfolio": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-portfolio", "method": "GET", "params": [{"description": "Portfolio id from pokedata-portfolios, or the full pokedata.io/u/<handle>/p/<portfolio_id> address", "in": "query", "name": "portfolio_id", "required": true, "type": "string", "x-example": "SuBoezskRp-Ue-UvO5vqMA"}], "path": "/pokedata/portfolio", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "portfolio_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-portfolio-value": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-portfolio-value", "method": "GET", "params": [{"description": "Portfolio id from pokedata-portfolios, or the full pokedata.io/u/<handle>/p/<portfolio_id> address", "in": "query", "name": "portfolio_id", "required": true, "type": "string", "x-example": "SuBoezskRp-Ue-UvO5vqMA"}], "path": "/pokedata/portfolio/value", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "portfolio_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-portfolios": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-portfolios", "method": "GET", "params": [{"description": "Search text over portfolio names, descriptions and handles, up to 200 characters; omit for the showcase list", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Ordering; defaults to featured", "enum": ["featured", "value", "views"], "in": "query", "name": "sort", "type": "string", "x-example": "views"}, {"description": "Page, from 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Portfolios per page, 1 to 100; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/pokedata/portfolios", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["featured", "value", "views"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-product-sales": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-product-sales", "method": "GET", "params": [{"description": "PokeData product ID", "in": "query", "name": "product_id", "required": true, "type": "integer", "x-example": 569}], "path": "/pokedata/product/sales", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-product-stats": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-product-stats", "method": "GET", "params": [{"description": "Comma-separated PokeData product IDs, up to 50", "in": "query", "name": "product_ids", "required": true, "type": "string", "x-example": "569"}], "path": "/pokedata/product/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_ids", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-products": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-products", "method": "GET", "params": [{"description": "Trading-card game; omit for every TCG", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string", "x-example": "Pokemon"}, {"description": "Product language", "enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"description": "Product type", "enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "type", "type": "string"}, {"description": "Release year, 1990-2100", "in": "query", "name": "year", "type": "integer", "x-example": 2025}, {"description": "Rows per page, 1-500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Zero-based offset; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/pokedata/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-products-facets": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-products-facets", "method": "GET", "params": [{"description": "Trading-card game; omit for every TCG", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}], "path": "/pokedata/products/facets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}], "security": ["ApiKeyAuth"]}, "pokedata-search": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-search", "method": "GET", "params": [{"description": "Search text, up to 200 characters; empty browses", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Index to search; defaults to cards", "enum": ["cards", "products"], "in": "query", "name": "type", "type": "string"}, {"description": "Trading-card game filter", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"description": "Language filter", "enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"description": "PokeData set ID filter", "in": "query", "name": "set_id", "type": "integer", "x-example": 49}, {"description": "Cards only: secret rares (true) or not (false)", "enum": ["true", "false"], "in": "query", "name": "secret", "type": "string"}, {"description": "Products only: product type", "enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "product_type", "type": "string"}, {"description": "Products only: release year, 1990-2100", "in": "query", "name": "year", "type": "integer", "x-example": 2025}, {"description": "Sort order; defaults to relevance", "enum": ["relevance", "name_asc", "name_desc", "release_date_desc", "release_date_asc"], "in": "query", "name": "sort", "type": "string"}, {"description": "Page, 1-100; defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-100; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/pokedata/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["cards", "products"], "in": "query", "name": "type", "type": "string"}, {"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "set_id", "type": "integer"}, {"enum": ["true", "false"], "in": "query", "name": "secret", "type": "string"}, {"enum": ["BATTLEBOX", "BLISTERPACK", "BOOSTERBOX", "BOOSTERPACK", "COLLECTIONBOX", "COLLECTIONCHEST", "DECK", "DECKBUILDBOX", "ELITETRAINERBOX", "JUMBOPACK", "LIMITEDSET", "MISCELLANEOUS", "PINCOLLECTION", "PREMIUMTRAINERBOX", "SHEET", "SPECIALBOX", "SPECIALPACK", "SPECIALSET", "STARTERSET", "STARTPACK", "TIN", "TRAINERCARDCOLLECTION"], "in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "year", "type": "integer"}, {"enum": ["relevance", "name_asc", "name_desc", "release_date_desc", "release_date_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-set": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-set", "method": "GET", "params": [{"description": "PokeData set ID from /pokedata/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 49}], "path": "/pokedata/set", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-set-cards": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-set-cards", "method": "GET", "params": [{"description": "PokeData set ID from /pokedata/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 49}, {"description": "Rows per page, 1-500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Zero-based offset; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/pokedata/set/cards", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-set-products": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-set-products", "method": "GET", "params": [{"description": "PokeData set ID from /pokedata/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 49}], "path": "/pokedata/set/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-sets": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-sets", "method": "GET", "params": [{"description": "Trading-card game; defaults to Pokemon", "enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string", "x-example": "Pokemon"}, {"description": "Set language filter", "enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"description": "Exact series name from series_list (case-insensitive)", "in": "query", "name": "series", "type": "string", "x-example": "Scarlet & Violet"}, {"description": "Rows per page, 1-500; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Zero-based offset; defaults to 0", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/pokedata/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["Pokemon", "Magic the Gathering", "Yugioh", "One Piece", "Digimon Card Game", "Flesh and Blood", "Union Arena", "MetaZoo", "Lorcana", "Dragon Ball Super Fusion World", "Gundam Card Game", "Star Wars Unlimited", "Sorcery Contested Realm", "Dragon Ball Z TCG", "Grand Archive"], "in": "query", "name": "tcg", "type": "string"}, {"enum": ["ENGLISH", "JAPANESE", "CHINESE"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "series", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "pokedata-sources": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-sources", "method": "GET", "params": [], "path": "/pokedata/sources", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "pokedata-tcgs": {"bodyParam": null, "bodyRequired": false, "id": "pokedata-tcgs", "method": "GET", "params": [], "path": "/pokedata/tcgs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["pokedata-card-sales", "pokedata-card-stats", "pokedata-marketplace-listing", "pokedata-marketplace-search", "pokedata-portfolio", "pokedata-portfolio-value", "pokedata-portfolios", "pokedata-product-sales", "pokedata-product-stats", "pokedata-products", "pokedata-products-facets", "pokedata-search", "pokedata-set", "pokedata-set-cards", "pokedata-set-products", "pokedata-sets", "pokedata-sources", "pokedata-tcgs"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-pokedata-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('card_sales') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-card-sales', params, response_type: response_type)
      end
      define_method('card_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-card-stats', params, response_type: response_type)
      end
      define_method('marketplace_listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-marketplace-listing', params, response_type: response_type)
      end
      define_method('marketplace_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-marketplace-search', params, response_type: response_type)
      end
      define_method('portfolio') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-portfolio', params, response_type: response_type)
      end
      define_method('portfolio_value') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-portfolio-value', params, response_type: response_type)
      end
      define_method('portfolios') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-portfolios', params, response_type: response_type)
      end
      define_method('product_sales') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-product-sales', params, response_type: response_type)
      end
      define_method('product_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-product-stats', params, response_type: response_type)
      end
      define_method('products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-products', params, response_type: response_type)
      end
      define_method('products_facets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-products-facets', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-search', params, response_type: response_type)
      end
      define_method('set') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-set', params, response_type: response_type)
      end
      define_method('set_cards') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-set-cards', params, response_type: response_type)
      end
      define_method('set_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-set-products', params, response_type: response_type)
      end
      define_method('sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-sets', params, response_type: response_type)
      end
      define_method('sources') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-sources', params, response_type: response_type)
      end
      define_method('tcgs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('pokedata-tcgs', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
