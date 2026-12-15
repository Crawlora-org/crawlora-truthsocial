# Crawlora Truth Social API client for PHP (`crawlora/truthsocial`)

This PHP package calls Crawlora's hosted Truth Social API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering public accounts, posts, group timelines, video, and live-show discovery. It does not call or scrape Truth Social directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-pricing)

## Install

```sh
composer require crawlora/truthsocial
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Truthsocial\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("truthsocial-account-lookup", ['acct' => 'realDonaldTrump']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 13 API operations.

## Supported Truth Social API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-truthsocial). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/docs/usage.md).
