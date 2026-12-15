require_relative "lib/crawlora/pokedata/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-pokedata"
  spec.version = Crawlora::Pokedata::VERSION
  spec.summary = "PokeData API client for Crawlora (18 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted PokeData API. Access trading card and sealed product catalogs, sales history, statistics, and public portfolios. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pokedata-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-pokedata", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-pokedata/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
