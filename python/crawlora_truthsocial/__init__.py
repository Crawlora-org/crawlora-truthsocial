"""Typed Truth Social client for the Crawlora hosted API."""

from .platform import TruthSocialClient, AsyncTruthSocialClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = TruthSocialClient
AsyncClient = AsyncTruthSocialClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Truth Social'
PLATFORM = 'truthsocial'
CONTRACT_REVISION = 'sha256:ba48a48c6331d5ab88011c397ad6aa1cc023055e8a842bdf5c42593486e7ad2d'

__all__ = [
    "TruthSocialClient", "AsyncTruthSocialClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
