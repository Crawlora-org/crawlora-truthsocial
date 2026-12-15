# Truth Social clients for Crawlora

Official Crawlora client packages for the hosted Truth Social API. Access 13 API endpoints covering public accounts, posts, group timelines, video, and live-show discovery from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Truth Social locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Truth Social or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/truthsocial`](javascript/README.md)
- Python: [`crawlora-truthsocial`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-truthsocial`](go.mod)
- Ruby: [`crawlora-truthsocial`](ruby/README.md)
- Java: [`net.crawlora:crawlora-truthsocial:0.1.0`](java/README.md)
- PHP: [`crawlora/truthsocial`](php/README.md)
- Rust: [`crawlora-truthsocial`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 13 selected public Truth Social API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/truthsocial/account/lookup` | `truthsocial-account-lookup` | Look up a Truth Social account by handle |
| `GET` | `/truthsocial/account/statuses` | `truthsocial-account-statuses` | List a Truth Social account's posts |
| `GET` | `/truthsocial/ads` | `truthsocial-ads` | List the ads Truth Social shows in its feeds |
| `GET` | `/truthsocial/group/lookup` | `truthsocial-group-lookup` | Look up a Truth Social group by slug |
| `GET` | `/truthsocial/group/timeline` | `truthsocial-group-timeline` | List a Truth Social group's posts |
| `GET` | `/truthsocial/instance` | `truthsocial-instance` | Get Truth Social's server description |
| `GET` | `/truthsocial/landing/statuses` | `truthsocial-landing-statuses` | List the posts on Truth Social's landing page |
| `GET` | `/truthsocial/oembed` | `truthsocial-oembed` | Get the oEmbed card for a Truth Social post URL |
| `GET` | `/truthsocial/status` | `truthsocial-status` | Get one Truth Social post |
| `GET` | `/truthsocial/subscription/plans` | `truthsocial-subscription-plans` | List Truth Social's subscription plans |
| `GET` | `/truthsocial/tv/live-shows` | `truthsocial-tv-live-shows` | List Truth Social TV channels and current shows |
| `GET` | `/truthsocial/video` | `truthsocial-video` | Get the playback renditions of a Truth Social video |
| `GET` | `/truthsocial/video/statuses` | `truthsocial-video-statuses` | Get the next video post in a Truth Social video feed |

## License

MIT. See [LICENSE](LICENSE).
