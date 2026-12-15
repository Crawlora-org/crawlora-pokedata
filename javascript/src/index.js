import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PokeDataClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-pokedata-js/0.1.0" });
    this["cardSales"] = (...args) => this.request("pokedata-card-sales", ...args);
    this["cardStats"] = (...args) => this.request("pokedata-card-stats", ...args);
    this["marketplaceListing"] = (...args) => this.request("pokedata-marketplace-listing", ...args);
    this["marketplaceSearch"] = (...args) => this.request("pokedata-marketplace-search", ...args);
    this["portfolio"] = (...args) => this.request("pokedata-portfolio", ...args);
    this["portfolioValue"] = (...args) => this.request("pokedata-portfolio-value", ...args);
    this["portfolios"] = (...args) => this.request("pokedata-portfolios", ...args);
    this["productSales"] = (...args) => this.request("pokedata-product-sales", ...args);
    this["productStats"] = (...args) => this.request("pokedata-product-stats", ...args);
    this["products"] = (...args) => this.request("pokedata-products", ...args);
    this["productsFacets"] = (...args) => this.request("pokedata-products-facets", ...args);
    this["search"] = (...args) => this.request("pokedata-search", ...args);
    this["set"] = (...args) => this.request("pokedata-set", ...args);
    this["setCards"] = (...args) => this.request("pokedata-set-cards", ...args);
    this["setProducts"] = (...args) => this.request("pokedata-set-products", ...args);
    this["sets"] = (...args) => this.request("pokedata-sets", ...args);
    this["sources"] = (...args) => this.request("pokedata-sources", ...args);
    this["tcgs"] = (...args) => this.request("pokedata-tcgs", ...args);
  }
}

export { PokeDataClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PokeDataClient;
