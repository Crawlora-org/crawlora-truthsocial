"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class TruthSocialClient(CrawloraClient):
    """Synchronous Truth Social API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-truthsocial-python/0.1.0')
        super().__init__(*args, **kwargs)

    def account_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-account-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def account_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-account-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    def ads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-ads', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-group-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    def group_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-group-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    def instance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-instance', params, response_type=response_type, timeout=timeout, headers=headers)

    def landing_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-landing-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    def oembed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-oembed', params, response_type=response_type, timeout=timeout, headers=headers)

    def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def subscription_plans(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-subscription-plans', params, response_type=response_type, timeout=timeout, headers=headers)

    def tv_live_shows(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-tv-live-shows', params, response_type=response_type, timeout=timeout, headers=headers)

    def video(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-video', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('truthsocial-video-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncTruthSocialClient(AsyncCrawloraClient):
    """Asynchronous Truth Social API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-truthsocial-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def account_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-account-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def account_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-account-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def ads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-ads', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_lookup(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-group-lookup', params, response_type=response_type, timeout=timeout, headers=headers)

    async def group_timeline(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-group-timeline', params, response_type=response_type, timeout=timeout, headers=headers)

    async def instance(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-instance', params, response_type=response_type, timeout=timeout, headers=headers)

    async def landing_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-landing-statuses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def oembed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-oembed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def subscription_plans(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-subscription-plans', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tv_live_shows(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-tv-live-shows', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-video', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_statuses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('truthsocial-video-statuses', params, response_type=response_type, timeout=timeout, headers=headers)
