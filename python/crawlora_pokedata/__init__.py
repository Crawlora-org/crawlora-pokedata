"""Typed PokeData client for the Crawlora hosted API."""

from .platform import PokeDataClient, AsyncPokeDataClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PokeDataClient
AsyncClient = AsyncPokeDataClient
__version__ = '0.1.0'
DISPLAY_NAME = 'PokeData'
PLATFORM = 'pokedata'
CONTRACT_REVISION = 'sha256:7ac18ef49c22f0b3d7bac2d2c011e47095fbd366da2abc4024715316f76ceeaa'

__all__ = [
    "PokeDataClient", "AsyncPokeDataClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
