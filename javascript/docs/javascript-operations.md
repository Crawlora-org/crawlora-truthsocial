# Crawlora Truth Social JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| truthsocial | `truthsocial.accountLookup` | `truthsocial-account-lookup` | `GET /truthsocial/account/lookup` | `acct` (query string required) | `ApiKeyAuth` | `TruthsocialAccountLookupResponse` |  |
| truthsocial | `truthsocial.accountStatuses` | `truthsocial-account-statuses` | `GET /truthsocial/account/statuses` | `id` (query string required)<br>`exclude_replies` (query boolean)<br>`only_replies` (query boolean)<br>`only_media` (query boolean)<br>`pinned` (query boolean)<br>`with_muted` (query boolean)<br>`max_id` (query string) | `ApiKeyAuth` | `TruthsocialAccountStatusesResponse` |  |
| truthsocial | `truthsocial.ads` | `truthsocial-ads` | `GET /truthsocial/ads` | `zone` (query number) | `ApiKeyAuth` | `TruthsocialAdsResponse` |  |
| truthsocial | `truthsocial.groupLookup` | `truthsocial-group-lookup` | `GET /truthsocial/group/lookup` | `slug` (query string required) | `ApiKeyAuth` | `TruthsocialGroupLookupResponse` |  |
| truthsocial | `truthsocial.groupTimeline` | `truthsocial-group-timeline` | `GET /truthsocial/group/timeline` | `id` (query string required)<br>`pinned` (query boolean)<br>`only_media` (query boolean)<br>`max_id` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `TruthsocialGroupTimelineResponse` |  |
| truthsocial | `truthsocial.instance` | `truthsocial-instance` | `GET /truthsocial/instance` | none | `ApiKeyAuth` | `TruthsocialInstanceResponse` |  |
| truthsocial | `truthsocial.landingStatuses` | `truthsocial-landing-statuses` | `GET /truthsocial/landing/statuses` | none | `ApiKeyAuth` | `TruthsocialLandingStatusesResponse` |  |
| truthsocial | `truthsocial.oembed` | `truthsocial-oembed` | `GET /truthsocial/oembed` | `url` (query string required)<br>`maxwidth` (query number)<br>`maxheight` (query number) | `ApiKeyAuth` | `TruthsocialOembedResponse` |  |
| truthsocial | `truthsocial.status` | `truthsocial-status` | `GET /truthsocial/status` | `id` (query string required) | `ApiKeyAuth` | `TruthsocialStatusResponse` |  |
| truthsocial | `truthsocial.subscriptionPlans` | `truthsocial-subscription-plans` | `GET /truthsocial/subscription/plans` | none | `ApiKeyAuth` | `TruthsocialSubscriptionPlansResponse` |  |
| truthsocial | `truthsocial.tvLiveShows` | `truthsocial-tv-live-shows` | `GET /truthsocial/tv/live-shows` | none | `ApiKeyAuth` | `TruthsocialTvLiveShowsResponse` |  |
| truthsocial | `truthsocial.video` | `truthsocial-video` | `GET /truthsocial/video` | `id` (query string required) | `ApiKeyAuth` | `TruthsocialVideoResponse` |  |
| truthsocial | `truthsocial.videoStatuses` | `truthsocial-video-statuses` | `GET /truthsocial/video/statuses` | `source` (query string)<br>`max_id` (query string) | `ApiKeyAuth` | `TruthsocialVideoStatusesResponse` |  |
