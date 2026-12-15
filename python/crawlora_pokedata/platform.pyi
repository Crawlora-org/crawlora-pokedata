from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelPokedataTcgsResponseDoc = TypedDict('ModelPokedataTcgsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataTcgsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataTcgsResponse = TypedDict('ModelPokedataTcgsResponse', {
    'tcgs': NotRequired[list[ModelPokedataTcg]],
    'total': NotRequired[int],
    'verified': NotRequired[str],
}, total=False)

ModelPokedataTcg = TypedDict('ModelPokedataTcg', {
    'has_sealed_products': NotRequired[bool],
    'languages': NotRequired[list[str]],
    'name': NotRequired[str],
}, total=False)

ModelPokedataSourcesResponseDoc = TypedDict('ModelPokedataSourcesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataSourcesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataSourcesResponse = TypedDict('ModelPokedataSourcesResponse', {
    'sources': NotRequired[list[ModelPokedataPriceSource]],
    'total': NotRequired[int],
}, total=False)

ModelPokedataPriceSource = TypedDict('ModelPokedataPriceSource', {
    'applies_to': NotRequired[list[str]],
    'code': NotRequired[float],
    'currency': NotRequired[str],
    'grade': NotRequired[float],
    'grader': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPokedataSetsResponseDoc = TypedDict('ModelPokedataSetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataSetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataSetsResponse = TypedDict('ModelPokedataSetsResponse', {
    'fetched_at': NotRequired[str],
    'language': NotRequired[str],
    'languages': NotRequired[list[ModelPokedataFacetCount]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'series': NotRequired[str],
    'series_list': NotRequired[list[ModelPokedataFacetCount]],
    'sets': NotRequired[list[ModelPokedataSet]],
    'tcg': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPokedataSet = TypedDict('ModelPokedataSet', {
    'banner_url': NotRequired[str],
    'code': NotRequired[str],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'live': NotRequired[bool],
    'name': NotRequired[str],
    'release_date': NotRequired[str],
    'series': NotRequired[str],
    'series_image_url': NotRequired[str],
    'symbol_url': NotRequired[str],
    'tcg': NotRequired[str],
    'tile_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPokedataFacetCount = TypedDict('ModelPokedataFacetCount', {
    'count': NotRequired[int],
    'value': NotRequired[str],
}, total=False)

ModelPokedataSetProductsResponseDoc = TypedDict('ModelPokedataSetProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataSetProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataSetProductsResponse = TypedDict('ModelPokedataSetProductsResponse', {
    'fetched_at': NotRequired[str],
    'products': NotRequired[list[ModelPokedataProduct]],
    'set_id': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelPokedataProduct = TypedDict('ModelPokedataProduct', {
    'hot': NotRequired[int],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'live': NotRequired[bool],
    'market_value': NotRequired[float],
    'name': NotRequired[str],
    'release_date': NotRequired[str],
    'series': NotRequired[str],
    'set_id': NotRequired[int],
    'tcg': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelPokedataSetCardsResponseDoc = TypedDict('ModelPokedataSetCardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataSetCardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataSetCardsResponse = TypedDict('ModelPokedataSetCardsResponse', {
    'cards': NotRequired[list[ModelPokedataCard]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'set_id': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelPokedataCard = TypedDict('ModelPokedataCard', {
    'hot': NotRequired[int],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'live': NotRequired[bool],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'prices': NotRequired[list[ModelPokedataCardPrice]],
    'release_date': NotRequired[str],
    'secret': NotRequired[bool],
    'set_code': NotRequired[str],
    'set_id': NotRequired[int],
    'set_name': NotRequired[str],
    'tcg': NotRequired[str],
    'tcgplayer_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPokedataCardPrice = TypedDict('ModelPokedataCardPrice', {
    'average': NotRequired[float],
    'currency': NotRequired[str],
    'grade': NotRequired[float],
    'grader': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
    'source': NotRequired[float],
}, total=False)

ModelPokedataSetResponseDoc = TypedDict('ModelPokedataSetResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataSetResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataSetResponse = TypedDict('ModelPokedataSetResponse', {
    'fetched_at': NotRequired[str],
    'price_sources': NotRequired[list[ModelPokedataStatSource]],
    'set': NotRequired[ModelPokedataSet],
}, total=False)

ModelPokedataStatSource = TypedDict('ModelPokedataStatSource', {
    'currency': NotRequired[str],
    'grade': NotRequired[float],
    'grader': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
    'source': NotRequired[float],
}, total=False)

ModelPokedataSearchResponseDoc = TypedDict('ModelPokedataSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataSearchResponse = TypedDict('ModelPokedataSearchResponse', {
    'cards': NotRequired[list[ModelPokedataCard]],
    'facets': NotRequired[ModelPokedataSearchFacets],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[dict[str, str]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'products': NotRequired[list[ModelPokedataProduct]],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'total': NotRequired[int],
    'total_pages': NotRequired[int],
    'type': NotRequired[str],
}, total=False)

ModelPokedataSearchFacets = TypedDict('ModelPokedataSearchFacets', {
    'languages': NotRequired[list[ModelPokedataFacetCount]],
    'tcgs': NotRequired[list[ModelPokedataFacetCount]],
    'types': NotRequired[list[ModelPokedataFacetCount]],
    'years': NotRequired[list[ModelPokedataFacetCount]],
}, total=False)

ModelPokedataProductFacetsResponseDoc = TypedDict('ModelPokedataProductFacetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataProductFacetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataProductFacetsResponse = TypedDict('ModelPokedataProductFacetsResponse', {
    'fetched_at': NotRequired[str],
    'languages': NotRequired[list[ModelPokedataFacetCount]],
    'series': NotRequired[list[ModelPokedataFacetCount]],
    'tcg': NotRequired[str],
    'tcgs': NotRequired[list[ModelPokedataFacetCount]],
    'total': NotRequired[int],
    'types': NotRequired[list[ModelPokedataFacetCount]],
    'years': NotRequired[list[ModelPokedataFacetCount]],
}, total=False)

ModelPokedataProductsResponseDoc = TypedDict('ModelPokedataProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataProductsResponse = TypedDict('ModelPokedataProductsResponse', {
    'fetched_at': NotRequired[str],
    'language': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'products': NotRequired[list[ModelPokedataProduct]],
    'tcg': NotRequired[str],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelPokedataStatsResponseDoc = TypedDict('ModelPokedataStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataStatsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataStatsResponse = TypedDict('ModelPokedataStatsResponse', {
    'asset_type': NotRequired[str],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[ModelPokedataAssetStats]],
    'total': NotRequired[int],
}, total=False)

ModelPokedataAssetStats = TypedDict('ModelPokedataAssetStats', {
    'id': NotRequired[int],
    'stats': NotRequired[list[ModelPokedataStat]],
}, total=False)

ModelPokedataStat = TypedDict('ModelPokedataStat', {
    'average': NotRequired[float],
    'currency': NotRequired[str],
    'grade': NotRequired[float],
    'grader': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
    'max': NotRequired[float],
    'median': NotRequired[float],
    'min': NotRequired[float],
    'num_transactions': NotRequired[int],
    'source': NotRequired[float],
    'stddev': NotRequired[float],
    'updated_at': NotRequired[str],
}, total=False)

ModelPokedataSalesResponseDoc = TypedDict('ModelPokedataSalesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataSalesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataSalesResponse = TypedDict('ModelPokedataSalesResponse', {
    'asset_type': NotRequired[str],
    'daily_averages': NotRequired[list[ModelPokedataDailyAverage]],
    'fetched_at': NotRequired[str],
    'id': NotRequired[int],
    'page': NotRequired[int],
    'sales': NotRequired[list[ModelPokedataSoldListing]],
    'tcgplayer': NotRequired[list[ModelPokedataTcgplayerSale]],
}, total=False)

ModelPokedataTcgplayerSale = TypedDict('ModelPokedataTcgplayerSale', {
    'created_at': NotRequired[str],
    'date': NotRequired[str],
    'id': NotRequired[int],
    'product_id': NotRequired[int],
    'sold_price': NotRequired[float],
}, total=False)

ModelPokedataSoldListing = TypedDict('ModelPokedataSoldListing', {
    'card_id': NotRequired[int],
    'date_sold': NotRequired[str],
    'grade': NotRequired[ModelPokedataStatSource],
    'id': NotRequired[int],
    'item_id': NotRequired[str],
    'marketplace': NotRequired[str],
    'num_bids': NotRequired[int],
    'product_id': NotRequired[int],
    'seller_handle': NotRequired[str],
    'set_id': NotRequired[int],
    'sold_price': NotRequired[float],
    'title': NotRequired[str],
}, total=False)

ModelPokedataDailyAverage = TypedDict('ModelPokedataDailyAverage', {
    'currency': NotRequired[str],
    'date': NotRequired[str],
    'grade': NotRequired[float],
    'grader': NotRequired[str],
    'key': NotRequired[str],
    'label': NotRequired[str],
    'sold_price': NotRequired[float],
    'source': NotRequired[float],
}, total=False)

ModelPokedataPortfoliosResponseDoc = TypedDict('ModelPokedataPortfoliosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataPortfoliosResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataPortfoliosResponse = TypedDict('ModelPokedataPortfoliosResponse', {
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'portfolios': NotRequired[list[ModelPokedataPortfolioSummary]],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'total_pages': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelPokedataPortfolioSummary = TypedDict('ModelPokedataPortfolioSummary', {
    'card_count': NotRequired[int],
    'cost_basis': NotRequired[float],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'favorite_count': NotRequired[int],
    'featured': NotRequired[bool],
    'handle': NotRequired[str],
    'hide_prices': NotRequired[bool],
    'image_urls': NotRequired[list[str]],
    'indexed_at': NotRequired[str],
    'like_count': NotRequired[int],
    'market_value': NotRequired[float],
    'name': NotRequired[str],
    'portfolio_id': NotRequired[str],
    'portfolio_uuid': NotRequired[str],
    'product_count': NotRequired[int],
    'profit_loss': NotRequired[float],
    'profit_loss_percent': NotRequired[float],
    'source_updated_at': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'view_count': NotRequired[int],
}, total=False)

ModelPokedataPortfolioValueResponseDoc = TypedDict('ModelPokedataPortfolioValueResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataPortfolioValueResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataPortfolioValueResponse = TypedDict('ModelPokedataPortfolioValueResponse', {
    'currency': NotRequired[str],
    'fetched_at': NotRequired[str],
    'name': NotRequired[str],
    'points': NotRequired[list[ModelPokedataPortfolioValuePoint]],
    'portfolio_id': NotRequired[str],
}, total=False)

ModelPokedataPortfolioValuePoint = TypedDict('ModelPokedataPortfolioValuePoint', {
    'date': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelPokedataPortfolioResponseDoc = TypedDict('ModelPokedataPortfolioResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataPortfolioResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataPortfolioResponse = TypedDict('ModelPokedataPortfolioResponse', {
    'card_count': NotRequired[int],
    'cards': NotRequired[list[ModelPokedataPortfolioCard]],
    'fetched_at': NotRequired[str],
    'portfolio': NotRequired[ModelPokedataPortfolioDetail],
    'product_count': NotRequired[int],
    'products': NotRequired[list[ModelPokedataPortfolioProduct]],
}, total=False)

ModelPokedataPortfolioProduct = TypedDict('ModelPokedataPortfolioProduct', {
    'cost_basis': NotRequired[float],
    'date_modified': NotRequired[str],
    'holding_id': NotRequired[int],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'market_value': NotRequired[float],
    'name': NotRequired[str],
    'product_id': NotRequired[int],
    'quantity': NotRequired[int],
    'release_date': NotRequired[str],
    'set_id': NotRequired[int],
    'set_name': NotRequired[str],
    'tcg': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelPokedataPortfolioDetail = TypedDict('ModelPokedataPortfolioDetail', {
    'contest': NotRequired[dict[str, Any]],
    'cost_basis': NotRequired[float],
    'description': NotRequired[str],
    'hide_prices': NotRequired[bool],
    'market_value': NotRequired[float],
    'name': NotRequired[str],
    'portfolio_id': NotRequired[str],
    'show_realized_gain': NotRequired[bool],
}, total=False)

ModelPokedataPortfolioCard = TypedDict('ModelPokedataPortfolioCard', {
    'card_id': NotRequired[int],
    'cost_basis': NotRequired[float],
    'date_modified': NotRequired[str],
    'grade': NotRequired[float],
    'holding_id': NotRequired[int],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'market_value': NotRequired[float],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'quantity': NotRequired[int],
    'secret': NotRequired[bool],
    'set_id': NotRequired[int],
    'set_name': NotRequired[str],
    'tcg': NotRequired[str],
}, total=False)

ModelPokedataMarketplaceSearchResponseDoc = TypedDict('ModelPokedataMarketplaceSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataMarketplaceSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataMarketplaceSearchResponse = TypedDict('ModelPokedataMarketplaceSearchResponse', {
    'fetched_at': NotRequired[str],
    'listings': NotRequired[list[ModelPokedataListing]],
    'query': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelPokedataListing = TypedDict('ModelPokedataListing', {
    'ask_price': NotRequired[float],
    'asset': NotRequired[ModelPokedataListingAsset],
    'buyer_id': NotRequired[str],
    'certification': NotRequired[str],
    'condition': NotRequired[str],
    'condition_label': NotRequired[str],
    'created_at': NotRequired[str],
    'currency': NotRequired[str],
    'custom_title': NotRequired[str],
    'grade': NotRequired[float],
    'grade_label': NotRequired[str],
    'has_active_accepted_offer': NotRequired[bool],
    'id': NotRequired[str],
    'image_urls': NotRequired[list[str]],
    'marketplace_id': NotRequired[str],
    'notes': NotRequired[str],
    'reservation_expires_at': NotRequired[str],
    'reservation_seconds_remaining': NotRequired[int],
    'reserved': NotRequired[bool],
    'reserved_at': NotRequired[str],
    'reserved_by_user_id': NotRequired[str],
    'reserved_payment_intent_id': NotRequired[str],
    'seller_handle': NotRequired[str],
    'seller_id': NotRequired[str],
    'seller_marketplace_restricted': NotRequired[bool],
    'seller_rating': NotRequired[float],
    'seller_review_count': NotRequired[int],
    'shipping_price': NotRequired[float],
    'show_market_price': NotRequired[bool],
    'sold_at': NotRequired[str],
    'status': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPokedataListingAsset = TypedDict('ModelPokedataListingAsset', {
    'card_id': NotRequired[int],
    'id': NotRequired[int],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'product_id': NotRequired[int],
    'set_name': NotRequired[str],
    'tcg': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelPokedataMarketplaceListingResponseDoc = TypedDict('ModelPokedataMarketplaceListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPokedataMarketplaceListingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPokedataMarketplaceListingResponse = TypedDict('ModelPokedataMarketplaceListingResponse', {
    'fetched_at': NotRequired[str],
    'listing': NotRequired[ModelPokedataListing],
}, total=False)

PokedataCardSalesResponse = ModelPokedataSalesResponseDoc
PokedataCardSalesParams = TypedDict('PokedataCardSalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'card_id': Required[int],
    'page': NotRequired[int],
}, total=False)

PokedataCardStatsResponse = ModelPokedataStatsResponseDoc
PokedataCardStatsParams = TypedDict('PokedataCardStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'card_ids': Required[str],
}, total=False)

PokedataMarketplaceListingResponse = ModelPokedataMarketplaceListingResponseDoc
PokedataMarketplaceListingParams = TypedDict('PokedataMarketplaceListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'listing_id': Required[str],
}, total=False)

PokedataMarketplaceSearchResponse = ModelPokedataMarketplaceSearchResponseDoc
PokedataMarketplaceSearchParams = TypedDict('PokedataMarketplaceSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

PokedataPortfolioResponse = ModelPokedataPortfolioResponseDoc
PokedataPortfolioParams = TypedDict('PokedataPortfolioParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfolioValueResponse = ModelPokedataPortfolioValueResponseDoc
PokedataPortfolioValueParams = TypedDict('PokedataPortfolioValueParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfoliosResponse = ModelPokedataPortfoliosResponseDoc
PokedataPortfoliosParams = TypedDict('PokedataPortfoliosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['featured', 'value', 'views']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataProductSalesResponse = ModelPokedataSalesResponseDoc
PokedataProductSalesParams = TypedDict('PokedataProductSalesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': Required[int],
}, total=False)

PokedataProductStatsResponse = ModelPokedataStatsResponseDoc
PokedataProductStatsParams = TypedDict('PokedataProductStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_ids': Required[str],
}, total=False)

PokedataProductsResponse = ModelPokedataProductsResponseDoc
PokedataProductsParams = TypedDict('PokedataProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataProductsFacetsResponse = ModelPokedataProductFacetsResponseDoc
PokedataProductsFacetsParams = TypedDict('PokedataProductsFacetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
}, total=False)

PokedataSearchResponse = ModelPokedataSearchResponseDoc
PokedataSearchParams = TypedDict('PokedataSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['cards', 'products']],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'set_id': NotRequired[int],
    'secret': NotRequired[Literal['true', 'false']],
    'product_type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'name_asc', 'name_desc', 'release_date_desc', 'release_date_asc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataSetResponse = ModelPokedataSetResponseDoc
PokedataSetParams = TypedDict('PokedataSetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set_id': Required[int],
}, total=False)

PokedataSetCardsResponse = ModelPokedataSetCardsResponseDoc
PokedataSetCardsParams = TypedDict('PokedataSetCardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSetProductsResponse = ModelPokedataSetProductsResponseDoc
PokedataSetProductsParams = TypedDict('PokedataSetProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set_id': Required[int],
}, total=False)

PokedataSetsResponse = ModelPokedataSetsResponseDoc
PokedataSetsParams = TypedDict('PokedataSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'series': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSourcesResponse = ModelPokedataSourcesResponseDoc
PokedataSourcesParams = TypedDict('PokedataSourcesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PokedataTcgsResponse = ModelPokedataTcgsResponseDoc
PokedataTcgsParams = TypedDict('PokedataTcgsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class PokedataGroup:
    @overload
    def card_sales(self, **params: Unpack[PokedataCardSalesStreamParams]) -> BinaryIO: ...
    @overload
    def card_sales(self, **params: Unpack[PokedataCardSalesTextResponseParams]) -> str: ...
    @overload
    def card_sales(self, **params: Unpack[PokedataCardSalesDefaultParams]) -> PokedataCardSalesResponse: ...
    @overload
    def card_stats(self, **params: Unpack[PokedataCardStatsStreamParams]) -> BinaryIO: ...
    @overload
    def card_stats(self, **params: Unpack[PokedataCardStatsTextResponseParams]) -> str: ...
    @overload
    def card_stats(self, **params: Unpack[PokedataCardStatsDefaultParams]) -> PokedataCardStatsResponse: ...
    @overload
    def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingDefaultParams]) -> PokedataMarketplaceListingResponse: ...
    @overload
    def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchDefaultParams]) -> PokedataMarketplaceSearchResponse: ...
    @overload
    def portfolio(self, **params: Unpack[PokedataPortfolioStreamParams]) -> BinaryIO: ...
    @overload
    def portfolio(self, **params: Unpack[PokedataPortfolioTextResponseParams]) -> str: ...
    @overload
    def portfolio(self, **params: Unpack[PokedataPortfolioDefaultParams]) -> PokedataPortfolioResponse: ...
    @overload
    def portfolio_value(self, **params: Unpack[PokedataPortfolioValueStreamParams]) -> BinaryIO: ...
    @overload
    def portfolio_value(self, **params: Unpack[PokedataPortfolioValueTextResponseParams]) -> str: ...
    @overload
    def portfolio_value(self, **params: Unpack[PokedataPortfolioValueDefaultParams]) -> PokedataPortfolioValueResponse: ...
    @overload
    def portfolios(self, **params: Unpack[PokedataPortfoliosStreamParams]) -> BinaryIO: ...
    @overload
    def portfolios(self, **params: Unpack[PokedataPortfoliosTextResponseParams]) -> str: ...
    @overload
    def portfolios(self, **params: Unpack[PokedataPortfoliosDefaultParams]) -> PokedataPortfoliosResponse: ...
    @overload
    def product_sales(self, **params: Unpack[PokedataProductSalesStreamParams]) -> BinaryIO: ...
    @overload
    def product_sales(self, **params: Unpack[PokedataProductSalesTextResponseParams]) -> str: ...
    @overload
    def product_sales(self, **params: Unpack[PokedataProductSalesDefaultParams]) -> PokedataProductSalesResponse: ...
    @overload
    def product_stats(self, **params: Unpack[PokedataProductStatsStreamParams]) -> BinaryIO: ...
    @overload
    def product_stats(self, **params: Unpack[PokedataProductStatsTextResponseParams]) -> str: ...
    @overload
    def product_stats(self, **params: Unpack[PokedataProductStatsDefaultParams]) -> PokedataProductStatsResponse: ...
    @overload
    def products(self, **params: Unpack[PokedataProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[PokedataProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[PokedataProductsDefaultParams]) -> PokedataProductsResponse: ...
    @overload
    def products_facets(self, **params: Unpack[PokedataProductsFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def products_facets(self, **params: Unpack[PokedataProductsFacetsTextResponseParams]) -> str: ...
    @overload
    def products_facets(self, **params: Unpack[PokedataProductsFacetsDefaultParams]) -> PokedataProductsFacetsResponse: ...
    @overload
    def search(self, **params: Unpack[PokedataSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PokedataSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PokedataSearchDefaultParams]) -> PokedataSearchResponse: ...
    @overload
    def set(self, **params: Unpack[PokedataSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[PokedataSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[PokedataSetDefaultParams]) -> PokedataSetResponse: ...
    @overload
    def set_cards(self, **params: Unpack[PokedataSetCardsStreamParams]) -> BinaryIO: ...
    @overload
    def set_cards(self, **params: Unpack[PokedataSetCardsTextResponseParams]) -> str: ...
    @overload
    def set_cards(self, **params: Unpack[PokedataSetCardsDefaultParams]) -> PokedataSetCardsResponse: ...
    @overload
    def set_products(self, **params: Unpack[PokedataSetProductsStreamParams]) -> BinaryIO: ...
    @overload
    def set_products(self, **params: Unpack[PokedataSetProductsTextResponseParams]) -> str: ...
    @overload
    def set_products(self, **params: Unpack[PokedataSetProductsDefaultParams]) -> PokedataSetProductsResponse: ...
    @overload
    def sets(self, **params: Unpack[PokedataSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[PokedataSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[PokedataSetsDefaultParams]) -> PokedataSetsResponse: ...
    @overload
    def sources(self, **params: Unpack[PokedataSourcesStreamParams]) -> BinaryIO: ...
    @overload
    def sources(self, **params: Unpack[PokedataSourcesTextResponseParams]) -> str: ...
    @overload
    def sources(self, **params: Unpack[PokedataSourcesDefaultParams]) -> PokedataSourcesResponse: ...
    @overload
    def tcgs(self, **params: Unpack[PokedataTcgsStreamParams]) -> BinaryIO: ...
    @overload
    def tcgs(self, **params: Unpack[PokedataTcgsTextResponseParams]) -> str: ...
    @overload
    def tcgs(self, **params: Unpack[PokedataTcgsDefaultParams]) -> PokedataTcgsResponse: ...

OperationId = Literal[
    'pokedata-card-sales',
    'pokedata-card-stats',
    'pokedata-marketplace-listing',
    'pokedata-marketplace-search',
    'pokedata-portfolio',
    'pokedata-portfolio-value',
    'pokedata-portfolios',
    'pokedata-product-sales',
    'pokedata-product-stats',
    'pokedata-products',
    'pokedata-products-facets',
    'pokedata-search',
    'pokedata-set',
    'pokedata-set-cards',
    'pokedata-set-products',
    'pokedata-sets',
    'pokedata-sources',
    'pokedata-tcgs',
]

class CrawloraClient:
    pokedata: PokedataGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-card-sales'],
        params: PokedataCardSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataCardSalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-card-stats'],
        params: PokedataCardStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataCardStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-marketplace-listing'],
        params: PokedataMarketplaceListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataMarketplaceListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-marketplace-search'],
        params: PokedataMarketplaceSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataMarketplaceSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-portfolio'],
        params: PokedataPortfolioParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataPortfolioResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-portfolio-value'],
        params: PokedataPortfolioValueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataPortfolioValueResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-portfolios'],
        params: PokedataPortfoliosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataPortfoliosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-product-sales'],
        params: PokedataProductSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductSalesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-product-stats'],
        params: PokedataProductStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-products'],
        params: PokedataProductsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-products-facets'],
        params: PokedataProductsFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductsFacetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-search'],
        params: PokedataSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-set'],
        params: PokedataSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-set-cards'],
        params: PokedataSetCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetCardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-set-products'],
        params: PokedataSetProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-sets'],
        params: PokedataSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-sources'],
        params: PokedataSourcesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSourcesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pokedata-tcgs'],
        params: PokedataTcgsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataTcgsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-card-sales'],
        params: PokedataCardSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataCardSalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-card-stats'],
        params: PokedataCardStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataCardStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-marketplace-listing'],
        params: PokedataMarketplaceListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataMarketplaceListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-marketplace-search'],
        params: PokedataMarketplaceSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataMarketplaceSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-portfolio'],
        params: PokedataPortfolioParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataPortfolioResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-portfolio-value'],
        params: PokedataPortfolioValueParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataPortfolioValueResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-portfolios'],
        params: PokedataPortfoliosParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataPortfoliosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-product-sales'],
        params: PokedataProductSalesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductSalesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-product-stats'],
        params: PokedataProductStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-products'],
        params: PokedataProductsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-products-facets'],
        params: PokedataProductsFacetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataProductsFacetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-search'],
        params: PokedataSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-set'],
        params: PokedataSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-set-cards'],
        params: PokedataSetCardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetCardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-set-products'],
        params: PokedataSetProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-sets'],
        params: PokedataSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-sources'],
        params: PokedataSourcesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataSourcesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pokedata-tcgs'],
        params: PokedataTcgsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PokedataTcgsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class PokeDataClient(CrawloraClient):
    def __enter__(self) -> PokeDataClient: ...
    @overload
    def card_sales(self, **params: Unpack[PokedataCardSalesStreamParams]) -> BinaryIO: ...
    @overload
    def card_sales(self, **params: Unpack[PokedataCardSalesTextResponseParams]) -> str: ...
    @overload
    def card_sales(self, **params: Unpack[PokedataCardSalesDefaultParams]) -> PokedataCardSalesResponse: ...
    @overload
    def card_stats(self, **params: Unpack[PokedataCardStatsStreamParams]) -> BinaryIO: ...
    @overload
    def card_stats(self, **params: Unpack[PokedataCardStatsTextResponseParams]) -> str: ...
    @overload
    def card_stats(self, **params: Unpack[PokedataCardStatsDefaultParams]) -> PokedataCardStatsResponse: ...
    @overload
    def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingDefaultParams]) -> PokedataMarketplaceListingResponse: ...
    @overload
    def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchDefaultParams]) -> PokedataMarketplaceSearchResponse: ...
    @overload
    def portfolio(self, **params: Unpack[PokedataPortfolioStreamParams]) -> BinaryIO: ...
    @overload
    def portfolio(self, **params: Unpack[PokedataPortfolioTextResponseParams]) -> str: ...
    @overload
    def portfolio(self, **params: Unpack[PokedataPortfolioDefaultParams]) -> PokedataPortfolioResponse: ...
    @overload
    def portfolio_value(self, **params: Unpack[PokedataPortfolioValueStreamParams]) -> BinaryIO: ...
    @overload
    def portfolio_value(self, **params: Unpack[PokedataPortfolioValueTextResponseParams]) -> str: ...
    @overload
    def portfolio_value(self, **params: Unpack[PokedataPortfolioValueDefaultParams]) -> PokedataPortfolioValueResponse: ...
    @overload
    def portfolios(self, **params: Unpack[PokedataPortfoliosStreamParams]) -> BinaryIO: ...
    @overload
    def portfolios(self, **params: Unpack[PokedataPortfoliosTextResponseParams]) -> str: ...
    @overload
    def portfolios(self, **params: Unpack[PokedataPortfoliosDefaultParams]) -> PokedataPortfoliosResponse: ...
    @overload
    def product_sales(self, **params: Unpack[PokedataProductSalesStreamParams]) -> BinaryIO: ...
    @overload
    def product_sales(self, **params: Unpack[PokedataProductSalesTextResponseParams]) -> str: ...
    @overload
    def product_sales(self, **params: Unpack[PokedataProductSalesDefaultParams]) -> PokedataProductSalesResponse: ...
    @overload
    def product_stats(self, **params: Unpack[PokedataProductStatsStreamParams]) -> BinaryIO: ...
    @overload
    def product_stats(self, **params: Unpack[PokedataProductStatsTextResponseParams]) -> str: ...
    @overload
    def product_stats(self, **params: Unpack[PokedataProductStatsDefaultParams]) -> PokedataProductStatsResponse: ...
    @overload
    def products(self, **params: Unpack[PokedataProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[PokedataProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[PokedataProductsDefaultParams]) -> PokedataProductsResponse: ...
    @overload
    def products_facets(self, **params: Unpack[PokedataProductsFacetsStreamParams]) -> BinaryIO: ...
    @overload
    def products_facets(self, **params: Unpack[PokedataProductsFacetsTextResponseParams]) -> str: ...
    @overload
    def products_facets(self, **params: Unpack[PokedataProductsFacetsDefaultParams]) -> PokedataProductsFacetsResponse: ...
    @overload
    def search(self, **params: Unpack[PokedataSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PokedataSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PokedataSearchDefaultParams]) -> PokedataSearchResponse: ...
    @overload
    def set(self, **params: Unpack[PokedataSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[PokedataSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[PokedataSetDefaultParams]) -> PokedataSetResponse: ...
    @overload
    def set_cards(self, **params: Unpack[PokedataSetCardsStreamParams]) -> BinaryIO: ...
    @overload
    def set_cards(self, **params: Unpack[PokedataSetCardsTextResponseParams]) -> str: ...
    @overload
    def set_cards(self, **params: Unpack[PokedataSetCardsDefaultParams]) -> PokedataSetCardsResponse: ...
    @overload
    def set_products(self, **params: Unpack[PokedataSetProductsStreamParams]) -> BinaryIO: ...
    @overload
    def set_products(self, **params: Unpack[PokedataSetProductsTextResponseParams]) -> str: ...
    @overload
    def set_products(self, **params: Unpack[PokedataSetProductsDefaultParams]) -> PokedataSetProductsResponse: ...
    @overload
    def sets(self, **params: Unpack[PokedataSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[PokedataSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[PokedataSetsDefaultParams]) -> PokedataSetsResponse: ...
    @overload
    def sources(self, **params: Unpack[PokedataSourcesStreamParams]) -> BinaryIO: ...
    @overload
    def sources(self, **params: Unpack[PokedataSourcesTextResponseParams]) -> str: ...
    @overload
    def sources(self, **params: Unpack[PokedataSourcesDefaultParams]) -> PokedataSourcesResponse: ...
    @overload
    def tcgs(self, **params: Unpack[PokedataTcgsStreamParams]) -> BinaryIO: ...
    @overload
    def tcgs(self, **params: Unpack[PokedataTcgsTextResponseParams]) -> str: ...
    @overload
    def tcgs(self, **params: Unpack[PokedataTcgsDefaultParams]) -> PokedataTcgsResponse: ...

class AsyncPokeDataClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPokeDataClient: ...
    pokedata: _AsyncPokedataGroup
    @overload
    async def card_sales(self, **params: Unpack[PokedataCardSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def card_sales(self, **params: Unpack[PokedataCardSalesTextResponseParams]) -> str: ...
    @overload
    async def card_sales(self, **params: Unpack[PokedataCardSalesDefaultParams]) -> PokedataCardSalesResponse: ...
    @overload
    async def card_stats(self, **params: Unpack[PokedataCardStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def card_stats(self, **params: Unpack[PokedataCardStatsTextResponseParams]) -> str: ...
    @overload
    async def card_stats(self, **params: Unpack[PokedataCardStatsDefaultParams]) -> PokedataCardStatsResponse: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingDefaultParams]) -> PokedataMarketplaceListingResponse: ...
    @overload
    async def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    async def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchDefaultParams]) -> PokedataMarketplaceSearchResponse: ...
    @overload
    async def portfolio(self, **params: Unpack[PokedataPortfolioStreamParams]) -> BinaryIO: ...
    @overload
    async def portfolio(self, **params: Unpack[PokedataPortfolioTextResponseParams]) -> str: ...
    @overload
    async def portfolio(self, **params: Unpack[PokedataPortfolioDefaultParams]) -> PokedataPortfolioResponse: ...
    @overload
    async def portfolio_value(self, **params: Unpack[PokedataPortfolioValueStreamParams]) -> BinaryIO: ...
    @overload
    async def portfolio_value(self, **params: Unpack[PokedataPortfolioValueTextResponseParams]) -> str: ...
    @overload
    async def portfolio_value(self, **params: Unpack[PokedataPortfolioValueDefaultParams]) -> PokedataPortfolioValueResponse: ...
    @overload
    async def portfolios(self, **params: Unpack[PokedataPortfoliosStreamParams]) -> BinaryIO: ...
    @overload
    async def portfolios(self, **params: Unpack[PokedataPortfoliosTextResponseParams]) -> str: ...
    @overload
    async def portfolios(self, **params: Unpack[PokedataPortfoliosDefaultParams]) -> PokedataPortfoliosResponse: ...
    @overload
    async def product_sales(self, **params: Unpack[PokedataProductSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def product_sales(self, **params: Unpack[PokedataProductSalesTextResponseParams]) -> str: ...
    @overload
    async def product_sales(self, **params: Unpack[PokedataProductSalesDefaultParams]) -> PokedataProductSalesResponse: ...
    @overload
    async def product_stats(self, **params: Unpack[PokedataProductStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_stats(self, **params: Unpack[PokedataProductStatsTextResponseParams]) -> str: ...
    @overload
    async def product_stats(self, **params: Unpack[PokedataProductStatsDefaultParams]) -> PokedataProductStatsResponse: ...
    @overload
    async def products(self, **params: Unpack[PokedataProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[PokedataProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[PokedataProductsDefaultParams]) -> PokedataProductsResponse: ...
    @overload
    async def products_facets(self, **params: Unpack[PokedataProductsFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def products_facets(self, **params: Unpack[PokedataProductsFacetsTextResponseParams]) -> str: ...
    @overload
    async def products_facets(self, **params: Unpack[PokedataProductsFacetsDefaultParams]) -> PokedataProductsFacetsResponse: ...
    @overload
    async def search(self, **params: Unpack[PokedataSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PokedataSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PokedataSearchDefaultParams]) -> PokedataSearchResponse: ...
    @overload
    async def set(self, **params: Unpack[PokedataSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[PokedataSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[PokedataSetDefaultParams]) -> PokedataSetResponse: ...
    @overload
    async def set_cards(self, **params: Unpack[PokedataSetCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def set_cards(self, **params: Unpack[PokedataSetCardsTextResponseParams]) -> str: ...
    @overload
    async def set_cards(self, **params: Unpack[PokedataSetCardsDefaultParams]) -> PokedataSetCardsResponse: ...
    @overload
    async def set_products(self, **params: Unpack[PokedataSetProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def set_products(self, **params: Unpack[PokedataSetProductsTextResponseParams]) -> str: ...
    @overload
    async def set_products(self, **params: Unpack[PokedataSetProductsDefaultParams]) -> PokedataSetProductsResponse: ...
    @overload
    async def sets(self, **params: Unpack[PokedataSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[PokedataSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[PokedataSetsDefaultParams]) -> PokedataSetsResponse: ...
    @overload
    async def sources(self, **params: Unpack[PokedataSourcesStreamParams]) -> BinaryIO: ...
    @overload
    async def sources(self, **params: Unpack[PokedataSourcesTextResponseParams]) -> str: ...
    @overload
    async def sources(self, **params: Unpack[PokedataSourcesDefaultParams]) -> PokedataSourcesResponse: ...
    @overload
    async def tcgs(self, **params: Unpack[PokedataTcgsStreamParams]) -> BinaryIO: ...
    @overload
    async def tcgs(self, **params: Unpack[PokedataTcgsTextResponseParams]) -> str: ...
    @overload
    async def tcgs(self, **params: Unpack[PokedataTcgsDefaultParams]) -> PokedataTcgsResponse: ...

class _AsyncPokedataGroup:
    @overload
    async def card_sales(self, **params: Unpack[PokedataCardSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def card_sales(self, **params: Unpack[PokedataCardSalesTextResponseParams]) -> str: ...
    @overload
    async def card_sales(self, **params: Unpack[PokedataCardSalesDefaultParams]) -> PokedataCardSalesResponse: ...
    @overload
    async def card_stats(self, **params: Unpack[PokedataCardStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def card_stats(self, **params: Unpack[PokedataCardStatsTextResponseParams]) -> str: ...
    @overload
    async def card_stats(self, **params: Unpack[PokedataCardStatsDefaultParams]) -> PokedataCardStatsResponse: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingTextResponseParams]) -> str: ...
    @overload
    async def marketplace_listing(self, **params: Unpack[PokedataMarketplaceListingDefaultParams]) -> PokedataMarketplaceListingResponse: ...
    @overload
    async def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchTextResponseParams]) -> str: ...
    @overload
    async def marketplace_search(self, **params: Unpack[PokedataMarketplaceSearchDefaultParams]) -> PokedataMarketplaceSearchResponse: ...
    @overload
    async def portfolio(self, **params: Unpack[PokedataPortfolioStreamParams]) -> BinaryIO: ...
    @overload
    async def portfolio(self, **params: Unpack[PokedataPortfolioTextResponseParams]) -> str: ...
    @overload
    async def portfolio(self, **params: Unpack[PokedataPortfolioDefaultParams]) -> PokedataPortfolioResponse: ...
    @overload
    async def portfolio_value(self, **params: Unpack[PokedataPortfolioValueStreamParams]) -> BinaryIO: ...
    @overload
    async def portfolio_value(self, **params: Unpack[PokedataPortfolioValueTextResponseParams]) -> str: ...
    @overload
    async def portfolio_value(self, **params: Unpack[PokedataPortfolioValueDefaultParams]) -> PokedataPortfolioValueResponse: ...
    @overload
    async def portfolios(self, **params: Unpack[PokedataPortfoliosStreamParams]) -> BinaryIO: ...
    @overload
    async def portfolios(self, **params: Unpack[PokedataPortfoliosTextResponseParams]) -> str: ...
    @overload
    async def portfolios(self, **params: Unpack[PokedataPortfoliosDefaultParams]) -> PokedataPortfoliosResponse: ...
    @overload
    async def product_sales(self, **params: Unpack[PokedataProductSalesStreamParams]) -> BinaryIO: ...
    @overload
    async def product_sales(self, **params: Unpack[PokedataProductSalesTextResponseParams]) -> str: ...
    @overload
    async def product_sales(self, **params: Unpack[PokedataProductSalesDefaultParams]) -> PokedataProductSalesResponse: ...
    @overload
    async def product_stats(self, **params: Unpack[PokedataProductStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_stats(self, **params: Unpack[PokedataProductStatsTextResponseParams]) -> str: ...
    @overload
    async def product_stats(self, **params: Unpack[PokedataProductStatsDefaultParams]) -> PokedataProductStatsResponse: ...
    @overload
    async def products(self, **params: Unpack[PokedataProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[PokedataProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[PokedataProductsDefaultParams]) -> PokedataProductsResponse: ...
    @overload
    async def products_facets(self, **params: Unpack[PokedataProductsFacetsStreamParams]) -> BinaryIO: ...
    @overload
    async def products_facets(self, **params: Unpack[PokedataProductsFacetsTextResponseParams]) -> str: ...
    @overload
    async def products_facets(self, **params: Unpack[PokedataProductsFacetsDefaultParams]) -> PokedataProductsFacetsResponse: ...
    @overload
    async def search(self, **params: Unpack[PokedataSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PokedataSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PokedataSearchDefaultParams]) -> PokedataSearchResponse: ...
    @overload
    async def set(self, **params: Unpack[PokedataSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[PokedataSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[PokedataSetDefaultParams]) -> PokedataSetResponse: ...
    @overload
    async def set_cards(self, **params: Unpack[PokedataSetCardsStreamParams]) -> BinaryIO: ...
    @overload
    async def set_cards(self, **params: Unpack[PokedataSetCardsTextResponseParams]) -> str: ...
    @overload
    async def set_cards(self, **params: Unpack[PokedataSetCardsDefaultParams]) -> PokedataSetCardsResponse: ...
    @overload
    async def set_products(self, **params: Unpack[PokedataSetProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def set_products(self, **params: Unpack[PokedataSetProductsTextResponseParams]) -> str: ...
    @overload
    async def set_products(self, **params: Unpack[PokedataSetProductsDefaultParams]) -> PokedataSetProductsResponse: ...
    @overload
    async def sets(self, **params: Unpack[PokedataSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[PokedataSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[PokedataSetsDefaultParams]) -> PokedataSetsResponse: ...
    @overload
    async def sources(self, **params: Unpack[PokedataSourcesStreamParams]) -> BinaryIO: ...
    @overload
    async def sources(self, **params: Unpack[PokedataSourcesTextResponseParams]) -> str: ...
    @overload
    async def sources(self, **params: Unpack[PokedataSourcesDefaultParams]) -> PokedataSourcesResponse: ...
    @overload
    async def tcgs(self, **params: Unpack[PokedataTcgsStreamParams]) -> BinaryIO: ...
    @overload
    async def tcgs(self, **params: Unpack[PokedataTcgsTextResponseParams]) -> str: ...
    @overload
    async def tcgs(self, **params: Unpack[PokedataTcgsDefaultParams]) -> PokedataTcgsResponse: ...

PokedataCardSalesDefaultParams = TypedDict('PokedataCardSalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'card_id': Required[int],
    'page': NotRequired[int],
}, total=False)

PokedataCardSalesTextResponseParams = TypedDict('PokedataCardSalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'card_id': Required[int],
    'page': NotRequired[int],
}, total=False)

PokedataCardSalesStreamParams = TypedDict('PokedataCardSalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'card_id': Required[int],
    'page': NotRequired[int],
}, total=False)

PokedataCardStatsDefaultParams = TypedDict('PokedataCardStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'card_ids': Required[str],
}, total=False)

PokedataCardStatsTextResponseParams = TypedDict('PokedataCardStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'card_ids': Required[str],
}, total=False)

PokedataCardStatsStreamParams = TypedDict('PokedataCardStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'card_ids': Required[str],
}, total=False)

PokedataMarketplaceListingDefaultParams = TypedDict('PokedataMarketplaceListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'listing_id': Required[str],
}, total=False)

PokedataMarketplaceListingTextResponseParams = TypedDict('PokedataMarketplaceListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'listing_id': Required[str],
}, total=False)

PokedataMarketplaceListingStreamParams = TypedDict('PokedataMarketplaceListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'listing_id': Required[str],
}, total=False)

PokedataMarketplaceSearchDefaultParams = TypedDict('PokedataMarketplaceSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

PokedataMarketplaceSearchTextResponseParams = TypedDict('PokedataMarketplaceSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

PokedataMarketplaceSearchStreamParams = TypedDict('PokedataMarketplaceSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

PokedataPortfolioDefaultParams = TypedDict('PokedataPortfolioDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfolioTextResponseParams = TypedDict('PokedataPortfolioTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfolioStreamParams = TypedDict('PokedataPortfolioStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfolioValueDefaultParams = TypedDict('PokedataPortfolioValueDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfolioValueTextResponseParams = TypedDict('PokedataPortfolioValueTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfolioValueStreamParams = TypedDict('PokedataPortfolioValueStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'portfolio_id': Required[str],
}, total=False)

PokedataPortfoliosDefaultParams = TypedDict('PokedataPortfoliosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['featured', 'value', 'views']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataPortfoliosTextResponseParams = TypedDict('PokedataPortfoliosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['featured', 'value', 'views']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataPortfoliosStreamParams = TypedDict('PokedataPortfoliosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'sort': NotRequired[Literal['featured', 'value', 'views']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataProductSalesDefaultParams = TypedDict('PokedataProductSalesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': Required[int],
}, total=False)

PokedataProductSalesTextResponseParams = TypedDict('PokedataProductSalesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': Required[int],
}, total=False)

PokedataProductSalesStreamParams = TypedDict('PokedataProductSalesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': Required[int],
}, total=False)

PokedataProductStatsDefaultParams = TypedDict('PokedataProductStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_ids': Required[str],
}, total=False)

PokedataProductStatsTextResponseParams = TypedDict('PokedataProductStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_ids': Required[str],
}, total=False)

PokedataProductStatsStreamParams = TypedDict('PokedataProductStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_ids': Required[str],
}, total=False)

PokedataProductsDefaultParams = TypedDict('PokedataProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataProductsTextResponseParams = TypedDict('PokedataProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataProductsStreamParams = TypedDict('PokedataProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataProductsFacetsDefaultParams = TypedDict('PokedataProductsFacetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
}, total=False)

PokedataProductsFacetsTextResponseParams = TypedDict('PokedataProductsFacetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
}, total=False)

PokedataProductsFacetsStreamParams = TypedDict('PokedataProductsFacetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
}, total=False)

PokedataSearchDefaultParams = TypedDict('PokedataSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['cards', 'products']],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'set_id': NotRequired[int],
    'secret': NotRequired[Literal['true', 'false']],
    'product_type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'name_asc', 'name_desc', 'release_date_desc', 'release_date_asc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataSearchTextResponseParams = TypedDict('PokedataSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['cards', 'products']],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'set_id': NotRequired[int],
    'secret': NotRequired[Literal['true', 'false']],
    'product_type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'name_asc', 'name_desc', 'release_date_desc', 'release_date_asc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataSearchStreamParams = TypedDict('PokedataSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'type': NotRequired[Literal['cards', 'products']],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'set_id': NotRequired[int],
    'secret': NotRequired[Literal['true', 'false']],
    'product_type': NotRequired[Literal['BATTLEBOX', 'BLISTERPACK', 'BOOSTERBOX', 'BOOSTERPACK', 'COLLECTIONBOX', 'COLLECTIONCHEST', 'DECK', 'DECKBUILDBOX', 'ELITETRAINERBOX', 'JUMBOPACK', 'LIMITEDSET', 'MISCELLANEOUS', 'PINCOLLECTION', 'PREMIUMTRAINERBOX', 'SHEET', 'SPECIALBOX', 'SPECIALPACK', 'SPECIALSET', 'STARTERSET', 'STARTPACK', 'TIN', 'TRAINERCARDCOLLECTION']],
    'year': NotRequired[int],
    'sort': NotRequired[Literal['relevance', 'name_asc', 'name_desc', 'release_date_desc', 'release_date_asc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

PokedataSetDefaultParams = TypedDict('PokedataSetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set_id': Required[int],
}, total=False)

PokedataSetTextResponseParams = TypedDict('PokedataSetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set_id': Required[int],
}, total=False)

PokedataSetStreamParams = TypedDict('PokedataSetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set_id': Required[int],
}, total=False)

PokedataSetCardsDefaultParams = TypedDict('PokedataSetCardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSetCardsTextResponseParams = TypedDict('PokedataSetCardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSetCardsStreamParams = TypedDict('PokedataSetCardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set_id': Required[int],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSetProductsDefaultParams = TypedDict('PokedataSetProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set_id': Required[int],
}, total=False)

PokedataSetProductsTextResponseParams = TypedDict('PokedataSetProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set_id': Required[int],
}, total=False)

PokedataSetProductsStreamParams = TypedDict('PokedataSetProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set_id': Required[int],
}, total=False)

PokedataSetsDefaultParams = TypedDict('PokedataSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'series': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSetsTextResponseParams = TypedDict('PokedataSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'series': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSetsStreamParams = TypedDict('PokedataSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tcg': NotRequired[Literal['Pokemon', 'Magic the Gathering', 'Yugioh', 'One Piece', 'Digimon Card Game', 'Flesh and Blood', 'Union Arena', 'MetaZoo', 'Lorcana', 'Dragon Ball Super Fusion World', 'Gundam Card Game', 'Star Wars Unlimited', 'Sorcery Contested Realm', 'Dragon Ball Z TCG', 'Grand Archive']],
    'language': NotRequired[Literal['ENGLISH', 'JAPANESE', 'CHINESE']],
    'series': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

PokedataSourcesDefaultParams = TypedDict('PokedataSourcesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PokedataSourcesTextResponseParams = TypedDict('PokedataSourcesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PokedataSourcesStreamParams = TypedDict('PokedataSourcesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PokedataTcgsDefaultParams = TypedDict('PokedataTcgsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PokedataTcgsTextResponseParams = TypedDict('PokedataTcgsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PokedataTcgsStreamParams = TypedDict('PokedataTcgsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
