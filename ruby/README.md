# Crawlora Truth Social API client for Ruby (`crawlora-truthsocial`)

This Ruby gem calls Crawlora's hosted Truth Social API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering public accounts, posts, group timelines, video, and live-show discovery; it does not call or scrape Truth Social directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-pricing)

## Install

```ruby
gem "crawlora-truthsocial"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/truthsocial"

client = Crawlora::Truthsocial::Client.new
result = client.request("truthsocial-account-lookup", JSON.parse("{\"acct\": \"realDonaldTrump\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 13 API operations.

```ruby
client = Crawlora::Truthsocial::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Truth Social API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-truthsocial) for account setup, the API operation reference, and release history.
