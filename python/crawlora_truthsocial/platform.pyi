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

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelTruthsocialResponseDoc = TypedDict('ModelTruthsocialResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

TruthsocialAccountLookupResponse = ModelTruthsocialResponseDoc
TruthsocialAccountLookupParams = TypedDict('TruthsocialAccountLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'acct': Required[str],
}, total=False)

TruthsocialAccountStatusesResponse = ModelTruthsocialResponseDoc
TruthsocialAccountStatusesParams = TypedDict('TruthsocialAccountStatusesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'exclude_replies': NotRequired[bool],
    'only_replies': NotRequired[bool],
    'only_media': NotRequired[bool],
    'pinned': NotRequired[bool],
    'with_muted': NotRequired[bool],
    'max_id': NotRequired[str],
}, total=False)

TruthsocialAdsResponse = ModelTruthsocialResponseDoc
TruthsocialAdsParams = TypedDict('TruthsocialAdsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'zone': NotRequired[int],
}, total=False)

TruthsocialGroupLookupResponse = ModelTruthsocialResponseDoc
TruthsocialGroupLookupParams = TypedDict('TruthsocialGroupLookupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

TruthsocialGroupTimelineResponse = ModelTruthsocialResponseDoc
TruthsocialGroupTimelineParams = TypedDict('TruthsocialGroupTimelineParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TruthsocialInstanceResponse = ModelTruthsocialResponseDoc
TruthsocialInstanceParams = TypedDict('TruthsocialInstanceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TruthsocialLandingStatusesResponse = ModelTruthsocialResponseDoc
TruthsocialLandingStatusesParams = TypedDict('TruthsocialLandingStatusesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TruthsocialOembedResponse = ModelTruthsocialResponseDoc
TruthsocialOembedParams = TypedDict('TruthsocialOembedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

TruthsocialStatusResponse = ModelTruthsocialResponseDoc
TruthsocialStatusParams = TypedDict('TruthsocialStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TruthsocialSubscriptionPlansResponse = ModelTruthsocialResponseDoc
TruthsocialSubscriptionPlansParams = TypedDict('TruthsocialSubscriptionPlansParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TruthsocialTvLiveShowsResponse = ModelTruthsocialResponseDoc
TruthsocialTvLiveShowsParams = TypedDict('TruthsocialTvLiveShowsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

TruthsocialVideoResponse = ModelTruthsocialResponseDoc
TruthsocialVideoParams = TypedDict('TruthsocialVideoParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

TruthsocialVideoStatusesResponse = ModelTruthsocialResponseDoc
TruthsocialVideoStatusesParams = TypedDict('TruthsocialVideoStatusesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'source': NotRequired[str],
    'max_id': NotRequired[str],
}, total=False)

class TruthsocialGroup:
    @overload
    def account_lookup(self, **params: Unpack[TruthsocialAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    def account_lookup(self, **params: Unpack[TruthsocialAccountLookupTextResponseParams]) -> str: ...
    @overload
    def account_lookup(self, **params: Unpack[TruthsocialAccountLookupDefaultParams]) -> TruthsocialAccountLookupResponse: ...
    @overload
    def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesTextResponseParams]) -> str: ...
    @overload
    def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesDefaultParams]) -> TruthsocialAccountStatusesResponse: ...
    @overload
    def ads(self, **params: Unpack[TruthsocialAdsStreamParams]) -> BinaryIO: ...
    @overload
    def ads(self, **params: Unpack[TruthsocialAdsTextResponseParams]) -> str: ...
    @overload
    def ads(self, **params: Unpack[TruthsocialAdsDefaultParams]) -> TruthsocialAdsResponse: ...
    @overload
    def group_lookup(self, **params: Unpack[TruthsocialGroupLookupStreamParams]) -> BinaryIO: ...
    @overload
    def group_lookup(self, **params: Unpack[TruthsocialGroupLookupTextResponseParams]) -> str: ...
    @overload
    def group_lookup(self, **params: Unpack[TruthsocialGroupLookupDefaultParams]) -> TruthsocialGroupLookupResponse: ...
    @overload
    def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineTextResponseParams]) -> str: ...
    @overload
    def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineDefaultParams]) -> TruthsocialGroupTimelineResponse: ...
    @overload
    def instance(self, **params: Unpack[TruthsocialInstanceStreamParams]) -> BinaryIO: ...
    @overload
    def instance(self, **params: Unpack[TruthsocialInstanceTextResponseParams]) -> str: ...
    @overload
    def instance(self, **params: Unpack[TruthsocialInstanceDefaultParams]) -> TruthsocialInstanceResponse: ...
    @overload
    def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesTextResponseParams]) -> str: ...
    @overload
    def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesDefaultParams]) -> TruthsocialLandingStatusesResponse: ...
    @overload
    def oembed(self, **params: Unpack[TruthsocialOembedStreamParams]) -> BinaryIO: ...
    @overload
    def oembed(self, **params: Unpack[TruthsocialOembedTextResponseParams]) -> str: ...
    @overload
    def oembed(self, **params: Unpack[TruthsocialOembedDefaultParams]) -> TruthsocialOembedResponse: ...
    @overload
    def status(self, **params: Unpack[TruthsocialStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[TruthsocialStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[TruthsocialStatusDefaultParams]) -> TruthsocialStatusResponse: ...
    @overload
    def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansStreamParams]) -> BinaryIO: ...
    @overload
    def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansTextResponseParams]) -> str: ...
    @overload
    def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansDefaultParams]) -> TruthsocialSubscriptionPlansResponse: ...
    @overload
    def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsTextResponseParams]) -> str: ...
    @overload
    def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsDefaultParams]) -> TruthsocialTvLiveShowsResponse: ...
    @overload
    def video(self, **params: Unpack[TruthsocialVideoStreamParams]) -> BinaryIO: ...
    @overload
    def video(self, **params: Unpack[TruthsocialVideoTextResponseParams]) -> str: ...
    @overload
    def video(self, **params: Unpack[TruthsocialVideoDefaultParams]) -> TruthsocialVideoResponse: ...
    @overload
    def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesTextResponseParams]) -> str: ...
    @overload
    def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesDefaultParams]) -> TruthsocialVideoStatusesResponse: ...

OperationId = Literal[
    'truthsocial-account-lookup',
    'truthsocial-account-statuses',
    'truthsocial-ads',
    'truthsocial-group-lookup',
    'truthsocial-group-timeline',
    'truthsocial-instance',
    'truthsocial-landing-statuses',
    'truthsocial-oembed',
    'truthsocial-status',
    'truthsocial-subscription-plans',
    'truthsocial-tv-live-shows',
    'truthsocial-video',
    'truthsocial-video-statuses',
]

class CrawloraClient:
    truthsocial: TruthsocialGroup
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
        operation_id: Literal['truthsocial-account-lookup'],
        params: TruthsocialAccountLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialAccountLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-account-statuses'],
        params: TruthsocialAccountStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialAccountStatusesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-ads'],
        params: TruthsocialAdsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialAdsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-group-lookup'],
        params: TruthsocialGroupLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialGroupLookupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-group-timeline'],
        params: TruthsocialGroupTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialGroupTimelineResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-instance'],
        params: TruthsocialInstanceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialInstanceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-landing-statuses'],
        params: TruthsocialLandingStatusesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialLandingStatusesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-oembed'],
        params: TruthsocialOembedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialOembedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-status'],
        params: TruthsocialStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-subscription-plans'],
        params: TruthsocialSubscriptionPlansParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialSubscriptionPlansResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-tv-live-shows'],
        params: TruthsocialTvLiveShowsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialTvLiveShowsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-video'],
        params: TruthsocialVideoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialVideoResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['truthsocial-video-statuses'],
        params: TruthsocialVideoStatusesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialVideoStatusesResponse: ...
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
        operation_id: Literal['truthsocial-account-lookup'],
        params: TruthsocialAccountLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialAccountLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-account-statuses'],
        params: TruthsocialAccountStatusesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialAccountStatusesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-ads'],
        params: TruthsocialAdsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialAdsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-group-lookup'],
        params: TruthsocialGroupLookupParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialGroupLookupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-group-timeline'],
        params: TruthsocialGroupTimelineParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialGroupTimelineResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-instance'],
        params: TruthsocialInstanceParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialInstanceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-landing-statuses'],
        params: TruthsocialLandingStatusesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialLandingStatusesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-oembed'],
        params: TruthsocialOembedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialOembedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-status'],
        params: TruthsocialStatusParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-subscription-plans'],
        params: TruthsocialSubscriptionPlansParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialSubscriptionPlansResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-tv-live-shows'],
        params: TruthsocialTvLiveShowsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialTvLiveShowsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-video'],
        params: TruthsocialVideoParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialVideoResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['truthsocial-video-statuses'],
        params: TruthsocialVideoStatusesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> TruthsocialVideoStatusesResponse: ...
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

class TruthSocialClient(CrawloraClient):
    def __enter__(self) -> TruthSocialClient: ...
    @overload
    def account_lookup(self, **params: Unpack[TruthsocialAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    def account_lookup(self, **params: Unpack[TruthsocialAccountLookupTextResponseParams]) -> str: ...
    @overload
    def account_lookup(self, **params: Unpack[TruthsocialAccountLookupDefaultParams]) -> TruthsocialAccountLookupResponse: ...
    @overload
    def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesTextResponseParams]) -> str: ...
    @overload
    def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesDefaultParams]) -> TruthsocialAccountStatusesResponse: ...
    @overload
    def ads(self, **params: Unpack[TruthsocialAdsStreamParams]) -> BinaryIO: ...
    @overload
    def ads(self, **params: Unpack[TruthsocialAdsTextResponseParams]) -> str: ...
    @overload
    def ads(self, **params: Unpack[TruthsocialAdsDefaultParams]) -> TruthsocialAdsResponse: ...
    @overload
    def group_lookup(self, **params: Unpack[TruthsocialGroupLookupStreamParams]) -> BinaryIO: ...
    @overload
    def group_lookup(self, **params: Unpack[TruthsocialGroupLookupTextResponseParams]) -> str: ...
    @overload
    def group_lookup(self, **params: Unpack[TruthsocialGroupLookupDefaultParams]) -> TruthsocialGroupLookupResponse: ...
    @overload
    def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineTextResponseParams]) -> str: ...
    @overload
    def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineDefaultParams]) -> TruthsocialGroupTimelineResponse: ...
    @overload
    def instance(self, **params: Unpack[TruthsocialInstanceStreamParams]) -> BinaryIO: ...
    @overload
    def instance(self, **params: Unpack[TruthsocialInstanceTextResponseParams]) -> str: ...
    @overload
    def instance(self, **params: Unpack[TruthsocialInstanceDefaultParams]) -> TruthsocialInstanceResponse: ...
    @overload
    def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesTextResponseParams]) -> str: ...
    @overload
    def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesDefaultParams]) -> TruthsocialLandingStatusesResponse: ...
    @overload
    def oembed(self, **params: Unpack[TruthsocialOembedStreamParams]) -> BinaryIO: ...
    @overload
    def oembed(self, **params: Unpack[TruthsocialOembedTextResponseParams]) -> str: ...
    @overload
    def oembed(self, **params: Unpack[TruthsocialOembedDefaultParams]) -> TruthsocialOembedResponse: ...
    @overload
    def status(self, **params: Unpack[TruthsocialStatusStreamParams]) -> BinaryIO: ...
    @overload
    def status(self, **params: Unpack[TruthsocialStatusTextResponseParams]) -> str: ...
    @overload
    def status(self, **params: Unpack[TruthsocialStatusDefaultParams]) -> TruthsocialStatusResponse: ...
    @overload
    def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansStreamParams]) -> BinaryIO: ...
    @overload
    def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansTextResponseParams]) -> str: ...
    @overload
    def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansDefaultParams]) -> TruthsocialSubscriptionPlansResponse: ...
    @overload
    def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsStreamParams]) -> BinaryIO: ...
    @overload
    def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsTextResponseParams]) -> str: ...
    @overload
    def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsDefaultParams]) -> TruthsocialTvLiveShowsResponse: ...
    @overload
    def video(self, **params: Unpack[TruthsocialVideoStreamParams]) -> BinaryIO: ...
    @overload
    def video(self, **params: Unpack[TruthsocialVideoTextResponseParams]) -> str: ...
    @overload
    def video(self, **params: Unpack[TruthsocialVideoDefaultParams]) -> TruthsocialVideoResponse: ...
    @overload
    def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesStreamParams]) -> BinaryIO: ...
    @overload
    def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesTextResponseParams]) -> str: ...
    @overload
    def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesDefaultParams]) -> TruthsocialVideoStatusesResponse: ...

class AsyncTruthSocialClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncTruthSocialClient: ...
    truthsocial: _AsyncTruthsocialGroup
    @overload
    async def account_lookup(self, **params: Unpack[TruthsocialAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def account_lookup(self, **params: Unpack[TruthsocialAccountLookupTextResponseParams]) -> str: ...
    @overload
    async def account_lookup(self, **params: Unpack[TruthsocialAccountLookupDefaultParams]) -> TruthsocialAccountLookupResponse: ...
    @overload
    async def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesTextResponseParams]) -> str: ...
    @overload
    async def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesDefaultParams]) -> TruthsocialAccountStatusesResponse: ...
    @overload
    async def ads(self, **params: Unpack[TruthsocialAdsStreamParams]) -> BinaryIO: ...
    @overload
    async def ads(self, **params: Unpack[TruthsocialAdsTextResponseParams]) -> str: ...
    @overload
    async def ads(self, **params: Unpack[TruthsocialAdsDefaultParams]) -> TruthsocialAdsResponse: ...
    @overload
    async def group_lookup(self, **params: Unpack[TruthsocialGroupLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def group_lookup(self, **params: Unpack[TruthsocialGroupLookupTextResponseParams]) -> str: ...
    @overload
    async def group_lookup(self, **params: Unpack[TruthsocialGroupLookupDefaultParams]) -> TruthsocialGroupLookupResponse: ...
    @overload
    async def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineTextResponseParams]) -> str: ...
    @overload
    async def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineDefaultParams]) -> TruthsocialGroupTimelineResponse: ...
    @overload
    async def instance(self, **params: Unpack[TruthsocialInstanceStreamParams]) -> BinaryIO: ...
    @overload
    async def instance(self, **params: Unpack[TruthsocialInstanceTextResponseParams]) -> str: ...
    @overload
    async def instance(self, **params: Unpack[TruthsocialInstanceDefaultParams]) -> TruthsocialInstanceResponse: ...
    @overload
    async def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesTextResponseParams]) -> str: ...
    @overload
    async def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesDefaultParams]) -> TruthsocialLandingStatusesResponse: ...
    @overload
    async def oembed(self, **params: Unpack[TruthsocialOembedStreamParams]) -> BinaryIO: ...
    @overload
    async def oembed(self, **params: Unpack[TruthsocialOembedTextResponseParams]) -> str: ...
    @overload
    async def oembed(self, **params: Unpack[TruthsocialOembedDefaultParams]) -> TruthsocialOembedResponse: ...
    @overload
    async def status(self, **params: Unpack[TruthsocialStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[TruthsocialStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[TruthsocialStatusDefaultParams]) -> TruthsocialStatusResponse: ...
    @overload
    async def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansStreamParams]) -> BinaryIO: ...
    @overload
    async def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansTextResponseParams]) -> str: ...
    @overload
    async def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansDefaultParams]) -> TruthsocialSubscriptionPlansResponse: ...
    @overload
    async def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsTextResponseParams]) -> str: ...
    @overload
    async def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsDefaultParams]) -> TruthsocialTvLiveShowsResponse: ...
    @overload
    async def video(self, **params: Unpack[TruthsocialVideoStreamParams]) -> BinaryIO: ...
    @overload
    async def video(self, **params: Unpack[TruthsocialVideoTextResponseParams]) -> str: ...
    @overload
    async def video(self, **params: Unpack[TruthsocialVideoDefaultParams]) -> TruthsocialVideoResponse: ...
    @overload
    async def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesTextResponseParams]) -> str: ...
    @overload
    async def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesDefaultParams]) -> TruthsocialVideoStatusesResponse: ...

class _AsyncTruthsocialGroup:
    @overload
    async def account_lookup(self, **params: Unpack[TruthsocialAccountLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def account_lookup(self, **params: Unpack[TruthsocialAccountLookupTextResponseParams]) -> str: ...
    @overload
    async def account_lookup(self, **params: Unpack[TruthsocialAccountLookupDefaultParams]) -> TruthsocialAccountLookupResponse: ...
    @overload
    async def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesTextResponseParams]) -> str: ...
    @overload
    async def account_statuses(self, **params: Unpack[TruthsocialAccountStatusesDefaultParams]) -> TruthsocialAccountStatusesResponse: ...
    @overload
    async def ads(self, **params: Unpack[TruthsocialAdsStreamParams]) -> BinaryIO: ...
    @overload
    async def ads(self, **params: Unpack[TruthsocialAdsTextResponseParams]) -> str: ...
    @overload
    async def ads(self, **params: Unpack[TruthsocialAdsDefaultParams]) -> TruthsocialAdsResponse: ...
    @overload
    async def group_lookup(self, **params: Unpack[TruthsocialGroupLookupStreamParams]) -> BinaryIO: ...
    @overload
    async def group_lookup(self, **params: Unpack[TruthsocialGroupLookupTextResponseParams]) -> str: ...
    @overload
    async def group_lookup(self, **params: Unpack[TruthsocialGroupLookupDefaultParams]) -> TruthsocialGroupLookupResponse: ...
    @overload
    async def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineStreamParams]) -> BinaryIO: ...
    @overload
    async def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineTextResponseParams]) -> str: ...
    @overload
    async def group_timeline(self, **params: Unpack[TruthsocialGroupTimelineDefaultParams]) -> TruthsocialGroupTimelineResponse: ...
    @overload
    async def instance(self, **params: Unpack[TruthsocialInstanceStreamParams]) -> BinaryIO: ...
    @overload
    async def instance(self, **params: Unpack[TruthsocialInstanceTextResponseParams]) -> str: ...
    @overload
    async def instance(self, **params: Unpack[TruthsocialInstanceDefaultParams]) -> TruthsocialInstanceResponse: ...
    @overload
    async def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesTextResponseParams]) -> str: ...
    @overload
    async def landing_statuses(self, **params: Unpack[TruthsocialLandingStatusesDefaultParams]) -> TruthsocialLandingStatusesResponse: ...
    @overload
    async def oembed(self, **params: Unpack[TruthsocialOembedStreamParams]) -> BinaryIO: ...
    @overload
    async def oembed(self, **params: Unpack[TruthsocialOembedTextResponseParams]) -> str: ...
    @overload
    async def oembed(self, **params: Unpack[TruthsocialOembedDefaultParams]) -> TruthsocialOembedResponse: ...
    @overload
    async def status(self, **params: Unpack[TruthsocialStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def status(self, **params: Unpack[TruthsocialStatusTextResponseParams]) -> str: ...
    @overload
    async def status(self, **params: Unpack[TruthsocialStatusDefaultParams]) -> TruthsocialStatusResponse: ...
    @overload
    async def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansStreamParams]) -> BinaryIO: ...
    @overload
    async def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansTextResponseParams]) -> str: ...
    @overload
    async def subscription_plans(self, **params: Unpack[TruthsocialSubscriptionPlansDefaultParams]) -> TruthsocialSubscriptionPlansResponse: ...
    @overload
    async def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsStreamParams]) -> BinaryIO: ...
    @overload
    async def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsTextResponseParams]) -> str: ...
    @overload
    async def tv_live_shows(self, **params: Unpack[TruthsocialTvLiveShowsDefaultParams]) -> TruthsocialTvLiveShowsResponse: ...
    @overload
    async def video(self, **params: Unpack[TruthsocialVideoStreamParams]) -> BinaryIO: ...
    @overload
    async def video(self, **params: Unpack[TruthsocialVideoTextResponseParams]) -> str: ...
    @overload
    async def video(self, **params: Unpack[TruthsocialVideoDefaultParams]) -> TruthsocialVideoResponse: ...
    @overload
    async def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesStreamParams]) -> BinaryIO: ...
    @overload
    async def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesTextResponseParams]) -> str: ...
    @overload
    async def video_statuses(self, **params: Unpack[TruthsocialVideoStatusesDefaultParams]) -> TruthsocialVideoStatusesResponse: ...

TruthsocialAccountLookupDefaultParams = TypedDict('TruthsocialAccountLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'acct': Required[str],
}, total=False)

TruthsocialAccountLookupTextResponseParams = TypedDict('TruthsocialAccountLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'acct': Required[str],
}, total=False)

TruthsocialAccountLookupStreamParams = TypedDict('TruthsocialAccountLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'acct': Required[str],
}, total=False)

TruthsocialAccountStatusesDefaultParams = TypedDict('TruthsocialAccountStatusesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'exclude_replies': NotRequired[bool],
    'only_replies': NotRequired[bool],
    'only_media': NotRequired[bool],
    'pinned': NotRequired[bool],
    'with_muted': NotRequired[bool],
    'max_id': NotRequired[str],
}, total=False)

TruthsocialAccountStatusesTextResponseParams = TypedDict('TruthsocialAccountStatusesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'exclude_replies': NotRequired[bool],
    'only_replies': NotRequired[bool],
    'only_media': NotRequired[bool],
    'pinned': NotRequired[bool],
    'with_muted': NotRequired[bool],
    'max_id': NotRequired[str],
}, total=False)

TruthsocialAccountStatusesStreamParams = TypedDict('TruthsocialAccountStatusesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'exclude_replies': NotRequired[bool],
    'only_replies': NotRequired[bool],
    'only_media': NotRequired[bool],
    'pinned': NotRequired[bool],
    'with_muted': NotRequired[bool],
    'max_id': NotRequired[str],
}, total=False)

TruthsocialAdsDefaultParams = TypedDict('TruthsocialAdsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'zone': NotRequired[int],
}, total=False)

TruthsocialAdsTextResponseParams = TypedDict('TruthsocialAdsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'zone': NotRequired[int],
}, total=False)

TruthsocialAdsStreamParams = TypedDict('TruthsocialAdsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'zone': NotRequired[int],
}, total=False)

TruthsocialGroupLookupDefaultParams = TypedDict('TruthsocialGroupLookupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

TruthsocialGroupLookupTextResponseParams = TypedDict('TruthsocialGroupLookupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

TruthsocialGroupLookupStreamParams = TypedDict('TruthsocialGroupLookupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

TruthsocialGroupTimelineDefaultParams = TypedDict('TruthsocialGroupTimelineDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TruthsocialGroupTimelineTextResponseParams = TypedDict('TruthsocialGroupTimelineTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TruthsocialGroupTimelineStreamParams = TypedDict('TruthsocialGroupTimelineStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'pinned': NotRequired[bool],
    'only_media': NotRequired[bool],
    'max_id': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

TruthsocialInstanceDefaultParams = TypedDict('TruthsocialInstanceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TruthsocialInstanceTextResponseParams = TypedDict('TruthsocialInstanceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TruthsocialInstanceStreamParams = TypedDict('TruthsocialInstanceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TruthsocialLandingStatusesDefaultParams = TypedDict('TruthsocialLandingStatusesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TruthsocialLandingStatusesTextResponseParams = TypedDict('TruthsocialLandingStatusesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TruthsocialLandingStatusesStreamParams = TypedDict('TruthsocialLandingStatusesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TruthsocialOembedDefaultParams = TypedDict('TruthsocialOembedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

TruthsocialOembedTextResponseParams = TypedDict('TruthsocialOembedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

TruthsocialOembedStreamParams = TypedDict('TruthsocialOembedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'url': Required[str],
    'maxwidth': NotRequired[int],
    'maxheight': NotRequired[int],
}, total=False)

TruthsocialStatusDefaultParams = TypedDict('TruthsocialStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TruthsocialStatusTextResponseParams = TypedDict('TruthsocialStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TruthsocialStatusStreamParams = TypedDict('TruthsocialStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TruthsocialSubscriptionPlansDefaultParams = TypedDict('TruthsocialSubscriptionPlansDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TruthsocialSubscriptionPlansTextResponseParams = TypedDict('TruthsocialSubscriptionPlansTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TruthsocialSubscriptionPlansStreamParams = TypedDict('TruthsocialSubscriptionPlansStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TruthsocialTvLiveShowsDefaultParams = TypedDict('TruthsocialTvLiveShowsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

TruthsocialTvLiveShowsTextResponseParams = TypedDict('TruthsocialTvLiveShowsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

TruthsocialTvLiveShowsStreamParams = TypedDict('TruthsocialTvLiveShowsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

TruthsocialVideoDefaultParams = TypedDict('TruthsocialVideoDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

TruthsocialVideoTextResponseParams = TypedDict('TruthsocialVideoTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

TruthsocialVideoStreamParams = TypedDict('TruthsocialVideoStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

TruthsocialVideoStatusesDefaultParams = TypedDict('TruthsocialVideoStatusesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'source': NotRequired[str],
    'max_id': NotRequired[str],
}, total=False)

TruthsocialVideoStatusesTextResponseParams = TypedDict('TruthsocialVideoStatusesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'source': NotRequired[str],
    'max_id': NotRequired[str],
}, total=False)

TruthsocialVideoStatusesStreamParams = TypedDict('TruthsocialVideoStatusesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'source': NotRequired[str],
    'max_id': NotRequired[str],
}, total=False)
