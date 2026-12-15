# crawlora-truthsocial — Truth Social API client for Python

Python client for Crawlora's hosted Truth Social API. It exposes 13 API endpoints covering public accounts, posts, group timelines, video, and live-show discovery. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-python-homepage); the package does not run a browser or scrape
Truth Social locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Truth Social or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-python-pricing)

## Install

```sh
python -m pip install crawlora-truthsocial
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=truthsocial-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_truthsocial import TruthSocialClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TruthSocialClient(api_key=api_key) as client:
    result_1 = client.account_lookup(acct='realDonaldTrump')
    print(result_1)
    result_2 = client.instance()
    print(result_2)
```

The package also exports `Client` as an alias for `TruthSocialClient`. Operation
methods are available directly in snake_case and through the `truthsocial`
group. The async package client is `AsyncTruthSocialClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_truthsocial import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.account_lookup(acct='realDonaldTrump')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/examples/python.py) for a complete usage example.

## Supported Truth Social API endpoints

This package exposes every route below through direct snake_case methods and the `truthsocial` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-truthsocial/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
