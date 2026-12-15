# @crawlora-org/truthsocial — Truth Social API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Truth Social API.
It exposes 13 API endpoints for public accounts, posts, group timelines, video, and live-show discovery through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-javascript-homepage). It does not run a browser or scrape Truth Social locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Truth Social or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-javascript-pricing)

## Install

```sh
npm install @crawlora-org/truthsocial
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { TruthSocialClient } from "@crawlora-org/truthsocial";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TruthSocialClient({ apiKey });
const result1 = await client.accountLookup({ acct: "realDonaldTrump" });
console.log(result1);
const result2 = await client.instance({});
console.log(result2);
```

The client also exports `Client` as an alias for `TruthSocialClient`. Operation
methods are available directly in camelCase and through the `truthsocial`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Truth Social API endpoints

This package exposes each route below as a direct method and through the `truthsocial` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
