"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class PokeDataClient(CrawloraClient):
    """Synchronous PokeData API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-pokedata-python/0.1.0')
        super().__init__(*args, **kwargs)

    def card_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-card-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    def card_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-card-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def marketplace_listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-marketplace-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    def marketplace_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-marketplace-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def portfolio(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-portfolio', params, response_type=response_type, timeout=timeout, headers=headers)

    def portfolio_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-portfolio-value', params, response_type=response_type, timeout=timeout, headers=headers)

    def portfolios(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-portfolios', params, response_type=response_type, timeout=timeout, headers=headers)

    def product_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-product-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    def product_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-product-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-products', params, response_type=response_type, timeout=timeout, headers=headers)

    def products_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-products-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-set', params, response_type=response_type, timeout=timeout, headers=headers)

    def set_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-set-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    def set_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-set-products', params, response_type=response_type, timeout=timeout, headers=headers)

    def sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    def sources(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-sources', params, response_type=response_type, timeout=timeout, headers=headers)

    def tcgs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('pokedata-tcgs', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncPokeDataClient(AsyncCrawloraClient):
    """Asynchronous PokeData API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-pokedata-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def card_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-card-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    async def card_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-card-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def marketplace_listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-marketplace-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def marketplace_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-marketplace-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def portfolio(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-portfolio', params, response_type=response_type, timeout=timeout, headers=headers)

    async def portfolio_value(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-portfolio-value', params, response_type=response_type, timeout=timeout, headers=headers)

    async def portfolios(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-portfolios', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product_sales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-product-sales', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product_stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-product-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-products', params, response_type=response_type, timeout=timeout, headers=headers)

    async def products_facets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-products-facets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-set', params, response_type=response_type, timeout=timeout, headers=headers)

    async def set_cards(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-set-cards', params, response_type=response_type, timeout=timeout, headers=headers)

    async def set_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-set-products', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sources(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-sources', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tcgs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('pokedata-tcgs', params, response_type=response_type, timeout=timeout, headers=headers)
