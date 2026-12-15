import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class PokeDataClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardSales(params: OperationParamsMap["pokedata-card-sales"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  cardStats(params: OperationParamsMap["pokedata-card-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketplaceListing(params: OperationParamsMap["pokedata-marketplace-listing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketplaceSearch(params: OperationParamsMap["pokedata-marketplace-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  portfolio(params: OperationParamsMap["pokedata-portfolio"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  portfolioValue(params: OperationParamsMap["pokedata-portfolio-value"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  portfolios(params?: OperationParamsMap["pokedata-portfolios"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productSales(params: OperationParamsMap["pokedata-product-sales"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productStats(params: OperationParamsMap["pokedata-product-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  products(params?: OperationParamsMap["pokedata-products"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productsFacets(params?: OperationParamsMap["pokedata-products-facets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["pokedata-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  set(params: OperationParamsMap["pokedata-set"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  setCards(params: OperationParamsMap["pokedata-set-cards"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  setProducts(params: OperationParamsMap["pokedata-set-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sets(params?: OperationParamsMap["pokedata-sets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sources(params?: OperationParamsMap["pokedata-sources"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tcgs(params?: OperationParamsMap["pokedata-tcgs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardSales(params: OperationParamsMap["pokedata-card-sales"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  cardStats(params: OperationParamsMap["pokedata-card-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketplaceListing(params: OperationParamsMap["pokedata-marketplace-listing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketplaceSearch(params: OperationParamsMap["pokedata-marketplace-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  portfolio(params: OperationParamsMap["pokedata-portfolio"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  portfolioValue(params: OperationParamsMap["pokedata-portfolio-value"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  portfolios(params?: OperationParamsMap["pokedata-portfolios"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productSales(params: OperationParamsMap["pokedata-product-sales"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productStats(params: OperationParamsMap["pokedata-product-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  products(params?: OperationParamsMap["pokedata-products"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productsFacets(params?: OperationParamsMap["pokedata-products-facets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["pokedata-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  set(params: OperationParamsMap["pokedata-set"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  setCards(params: OperationParamsMap["pokedata-set-cards"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  setProducts(params: OperationParamsMap["pokedata-set-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sets(params?: OperationParamsMap["pokedata-sets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sources(params?: OperationParamsMap["pokedata-sources"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tcgs(params?: OperationParamsMap["pokedata-tcgs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  cardSales(...args: OperationRequestArgs<"pokedata-card-sales">): Promise<OperationResponseMap["pokedata-card-sales"]>;
  cardStats(...args: OperationRequestArgs<"pokedata-card-stats">): Promise<OperationResponseMap["pokedata-card-stats"]>;
  marketplaceListing(...args: OperationRequestArgs<"pokedata-marketplace-listing">): Promise<OperationResponseMap["pokedata-marketplace-listing"]>;
  marketplaceSearch(...args: OperationRequestArgs<"pokedata-marketplace-search">): Promise<OperationResponseMap["pokedata-marketplace-search"]>;
  portfolio(...args: OperationRequestArgs<"pokedata-portfolio">): Promise<OperationResponseMap["pokedata-portfolio"]>;
  portfolioValue(...args: OperationRequestArgs<"pokedata-portfolio-value">): Promise<OperationResponseMap["pokedata-portfolio-value"]>;
  portfolios(...args: OperationRequestArgs<"pokedata-portfolios">): Promise<OperationResponseMap["pokedata-portfolios"]>;
  productSales(...args: OperationRequestArgs<"pokedata-product-sales">): Promise<OperationResponseMap["pokedata-product-sales"]>;
  productStats(...args: OperationRequestArgs<"pokedata-product-stats">): Promise<OperationResponseMap["pokedata-product-stats"]>;
  products(...args: OperationRequestArgs<"pokedata-products">): Promise<OperationResponseMap["pokedata-products"]>;
  productsFacets(...args: OperationRequestArgs<"pokedata-products-facets">): Promise<OperationResponseMap["pokedata-products-facets"]>;
  search(...args: OperationRequestArgs<"pokedata-search">): Promise<OperationResponseMap["pokedata-search"]>;
  set(...args: OperationRequestArgs<"pokedata-set">): Promise<OperationResponseMap["pokedata-set"]>;
  setCards(...args: OperationRequestArgs<"pokedata-set-cards">): Promise<OperationResponseMap["pokedata-set-cards"]>;
  setProducts(...args: OperationRequestArgs<"pokedata-set-products">): Promise<OperationResponseMap["pokedata-set-products"]>;
  sets(...args: OperationRequestArgs<"pokedata-sets">): Promise<OperationResponseMap["pokedata-sets"]>;
  sources(...args: OperationRequestArgs<"pokedata-sources">): Promise<OperationResponseMap["pokedata-sources"]>;
  tcgs(...args: OperationRequestArgs<"pokedata-tcgs">): Promise<OperationResponseMap["pokedata-tcgs"]>;
}
export { PokeDataClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default PokeDataClient;
