# Crawlora Truth Social Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| truthsocial | `truthsocial.account_lookup` | `truthsocial-account-lookup` | `GET /truthsocial/account/lookup` | `acct` (query String required) | `ApiKeyAuth` | `TruthsocialAccountLookupResponse` |  |
| truthsocial | `truthsocial.account_statuses` | `truthsocial-account-statuses` | `GET /truthsocial/account/statuses` | `id` (query String required)<br>`exclude_replies` (query bool)<br>`only_replies` (query bool)<br>`only_media` (query bool)<br>`pinned` (query bool)<br>`with_muted` (query bool)<br>`max_id` (query String) | `ApiKeyAuth` | `TruthsocialAccountStatusesResponse` |  |
| truthsocial | `truthsocial.ads` | `truthsocial-ads` | `GET /truthsocial/ads` | `zone` (query i64) | `ApiKeyAuth` | `TruthsocialAdsResponse` |  |
| truthsocial | `truthsocial.group_lookup` | `truthsocial-group-lookup` | `GET /truthsocial/group/lookup` | `slug` (query String required) | `ApiKeyAuth` | `TruthsocialGroupLookupResponse` |  |
| truthsocial | `truthsocial.group_timeline` | `truthsocial-group-timeline` | `GET /truthsocial/group/timeline` | `id` (query String required)<br>`pinned` (query bool)<br>`only_media` (query bool)<br>`max_id` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `TruthsocialGroupTimelineResponse` |  |
| truthsocial | `truthsocial.instance` | `truthsocial-instance` | `GET /truthsocial/instance` | none | `ApiKeyAuth` | `TruthsocialInstanceResponse` |  |
| truthsocial | `truthsocial.landing_statuses` | `truthsocial-landing-statuses` | `GET /truthsocial/landing/statuses` | none | `ApiKeyAuth` | `TruthsocialLandingStatusesResponse` |  |
| truthsocial | `truthsocial.oembed` | `truthsocial-oembed` | `GET /truthsocial/oembed` | `url` (query String required)<br>`maxwidth` (query i64)<br>`maxheight` (query i64) | `ApiKeyAuth` | `TruthsocialOembedResponse` |  |
| truthsocial | `truthsocial.status` | `truthsocial-status` | `GET /truthsocial/status` | `id` (query String required) | `ApiKeyAuth` | `TruthsocialStatusResponse` |  |
| truthsocial | `truthsocial.subscription_plans` | `truthsocial-subscription-plans` | `GET /truthsocial/subscription/plans` | none | `ApiKeyAuth` | `TruthsocialSubscriptionPlansResponse` |  |
| truthsocial | `truthsocial.tv_live_shows` | `truthsocial-tv-live-shows` | `GET /truthsocial/tv/live-shows` | none | `ApiKeyAuth` | `TruthsocialTvLiveShowsResponse` |  |
| truthsocial | `truthsocial.video` | `truthsocial-video` | `GET /truthsocial/video` | `id` (query String required) | `ApiKeyAuth` | `TruthsocialVideoResponse` |  |
| truthsocial | `truthsocial.video_statuses` | `truthsocial-video-statuses` | `GET /truthsocial/video/statuses` | `source` (query String)<br>`max_id` (query String) | `ApiKeyAuth` | `TruthsocialVideoStatusesResponse` |  |
