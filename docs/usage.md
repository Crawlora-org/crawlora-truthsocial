# Truth Social API endpoint reference and client usage

This reference lists all 13 public Truth Social API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/truthsocial`, `crawlora-truthsocial`, and `crawlora-truthsocial` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Truth Social locally; Crawlora is independent from and not endorsed by Truth Social or its owners.

The package tracks the public API contract revision `sha256:ba48a48c6331d5ab88011c397ad6aa1cc023055e8a842bdf5c42593486e7ad2d` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `truthsocial`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `accountLookup` | `account_lookup` | `truthsocial.account_lookup` | `GET /truthsocial/account/lookup` | `acct` (query, required) | Look up a Truth Social account by handle |
| `accountStatuses` | `account_statuses` | `truthsocial.account_statuses` | `GET /truthsocial/account/statuses` | `id` (query, required), `exclude_replies` (query, optional), `only_replies` (query, optional), `only_media` (query, optional), `pinned` (query, optional), `with_muted` (query, optional), `max_id` (query, optional) | List a Truth Social account's posts |
| `ads` | `ads` | `truthsocial.ads` | `GET /truthsocial/ads` | `zone` (query, optional) | List the ads Truth Social shows in its feeds |
| `groupLookup` | `group_lookup` | `truthsocial.group_lookup` | `GET /truthsocial/group/lookup` | `slug` (query, required) | Look up a Truth Social group by slug |
| `groupTimeline` | `group_timeline` | `truthsocial.group_timeline` | `GET /truthsocial/group/timeline` | `id` (query, required), `pinned` (query, optional), `only_media` (query, optional), `max_id` (query, optional), `limit` (query, optional) | List a Truth Social group's posts |
| `instance` | `instance` | `truthsocial.instance` | `GET /truthsocial/instance` | — | Get Truth Social's server description |
| `landingStatuses` | `landing_statuses` | `truthsocial.landing_statuses` | `GET /truthsocial/landing/statuses` | — | List the posts on Truth Social's landing page |
| `oembed` | `oembed` | `truthsocial.oembed` | `GET /truthsocial/oembed` | `url` (query, required), `maxwidth` (query, optional), `maxheight` (query, optional) | Get the oEmbed card for a Truth Social post URL |
| `status` | `status` | `truthsocial.status` | `GET /truthsocial/status` | `id` (query, required) | Get one Truth Social post |
| `subscriptionPlans` | `subscription_plans` | `truthsocial.subscription_plans` | `GET /truthsocial/subscription/plans` | — | List Truth Social's subscription plans |
| `tvLiveShows` | `tv_live_shows` | `truthsocial.tv_live_shows` | `GET /truthsocial/tv/live-shows` | — | List Truth Social TV channels and current shows |
| `video` | `video` | `truthsocial.video` | `GET /truthsocial/video` | `id` (query, required) | Get the playback renditions of a Truth Social video |
| `videoStatuses` | `video_statuses` | `truthsocial.video_statuses` | `GET /truthsocial/video/statuses` | `source` (query, optional), `max_id` (query, optional) | Get the next video post in a Truth Social video feed |

## Client forms

- JavaScript: import `TruthSocialClient` (also exported as `Client`) from `@crawlora-org/truthsocial`; use `new TruthSocialClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `TruthSocialClient` (also exported as `Client`) from `crawlora_truthsocial`; use `with TruthSocialClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncTruthSocialClient`, used with `async with` and `await`.
- Rust: add `crawlora-truthsocial` with Cargo; import `Client` and the generated operation parameter struct, then call `client.truthsocial.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
