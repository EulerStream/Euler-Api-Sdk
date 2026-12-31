# TikTok LIVE API SDK for Python

[![PyPI version](https://img.shields.io/pypi/v/TikTokLiveApiSdk?color=0274b5)](https://pypi.org/project/TikTokLiveApiSdk/)
[![PyPI downloads](https://img.shields.io/pypi/dm/TikTokLiveApiSdk)](https://pypi.org/project/TikTokLiveApiSdk/)
[![Python versions](https://img.shields.io/pypi/pyversions/TikTokLiveApiSdk)](https://pypi.org/project/TikTokLiveApiSdk/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`TikTokLiveApiSdk` is the official Python client for the [EulerStream TikTok LIVE API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text). Connect to any TikTok LIVE stream by `@username` and receive real-time **chat messages, gifts, likes, follows, shares, viewer counts, room stats and PK battles** over a managed WebSocket, plus fully typed sync and async clients for LIVE rooms, creators, gifts, rankings, LIVE alerts, moderation and agencies.

EulerStream is the managed TikTok LIVE backend behind [TikTokLive](https://github.com/isaackogan/TikTokLive), the most popular Python library for TikTok LIVE. The connection layer is hosted and maintained for you, so your integration keeps working when TikTok changes its webcast protocol.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok or ByteDance.

This package covers TikTok LIVE only. For TikTok user profiles, videos, search, OAuth, request signing or captcha solving, install [`TikTokApiSdk`](https://pypi.org/project/TikTokApiSdk/). For everything in one client, including Kick, Twitch, YouTube, Shopee, eBay and Whatnot, install the full SDK, [`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/).

## Installation

```bash
pip install TikTokLiveApiSdk
```

Requires Python 3.11+. Built on [httpx](https://www.python-httpx.org/) and [attrs](https://www.attrs.org/); every endpoint has `sync`, `sync_detailed`, `asyncio` and `asyncio_detailed` variants and ships with full type hints (`py.typed`).

## TikTok LIVE API quick start

1. [Create a free EulerStream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first calls:

```python
from TikTokLiveApiSdk import AuthenticatedClient
from TikTokLiveApiSdk.api.tik_tok_live import retrieve_hashtag_list
from TikTokLiveApiSdk.api.tik_tok_live_gifts import retrieve_webcast_gifts
from TikTokLiveApiSdk.api.tik_tok_live_rooms import fetch_webcast_url

client = AuthenticatedClient(base_url="https://api.eulerstream.com", token="YOUR_API_KEY")

with client as c:
    # List the hashtags TikTok LIVE streams are grouped under
    hashtags = retrieve_hashtag_list.sync(client=c)
    print(hashtags.message)

    # Get the TikTok LIVE gift list (names, diamond values, images) as a JSON file to download
    gifts = retrieve_webcast_gifts.sync(client=c)
    print(gifts.url)

    # Fetch the TikTok LIVE WebSocket URL + first payload for a LIVE room (protobuf)
    webcast = fetch_webcast_url.sync_detailed(room_id="7318296342189919018", client=c)
    print(webcast.status_code)
```

The same calls with asyncio:

```python
import asyncio
from TikTokLiveApiSdk import AuthenticatedClient
from TikTokLiveApiSdk.api.tik_tok_live import retrieve_hashtag_list

async def main():
    async with AuthenticatedClient(base_url="https://api.eulerstream.com", token="YOUR_API_KEY") as c:
        hashtags = await retrieve_hashtag_list.asyncio(client=c)
        print(hashtags.message)

asyncio.run(main())
```

Business plans can resolve a LIVE room straight from the creator's `@username` with `TikTokLiveApiSdk.api.tik_tok_live_anchors.fetch_webcast_url_by_unique_id`. `AuthenticatedClient` sends your key in the `X-Api-Key` header; use `TikTokLiveApiSdk.Client` for the handful of routes that allow anonymous access.

## What you can build with the TikTok LIVE API

- **Live stream overlays** for OBS and browser sources showing TikTok LIVE chat, gifts and top gifters
- **Gift and follow alerts** that trigger sounds, animations or webhooks in real time
- **TikTok LIVE games** controlled by chat commands or gifts
- **Chatbots and moderation tools** that respond to and moderate TikTok LIVE chat
- **Analytics dashboards** tracking diamonds, viewer retention and top supporters
- **LIVE monitoring**: bulk "is this creator live?" checks and LIVE start/end alerts for thousands of accounts

## TikTok LIVE API coverage

Every TikTok LIVE path/method in the [EulerStream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text) becomes a module under `TikTokLiveApiSdk.api.<group>`, so the SDK always matches the live API.

| Module | TikTok LIVE API group |
|---|---|
| `api.tik_tok_live` | Core TikTok LIVE: bulk live checks, webcast feed, hashtag lists, rankings |
| `api.tik_tok_live_anchors` | Creators: webcast URL by `@username`, room info / ID / cover, gift gallery, earnings, moderators, LIVE analytics |
| `api.tik_tok_live_rooms` | LIVE rooms: webcast URL by room ID, room info, room gifts, send chat |
| `api.tik_tok_live_events` | LIVE events a creator has scheduled |
| `api.tik_tok_live_gifts` | TikTok LIVE gifts: the gift list, search and single-gift lookup |
| `api.tik_tok_live_rankings` | Creator leaderboards, rankings and ranking history |
| `api.tik_tok_live_agencies` | TikTok LIVE agency catalog |
| `api.tik_tok_live_alerts` / `api.tik_tok_live_alert_targets` | TikTok LIVE start/end alerts and webhook targets |
| `api.tik_tok_live_moderation` | Kicks, bans, mutes, sensitive words and comment toggles |
| `api.tik_tok_web_socket_api` | Your cloud WebSocket connections and their state |
| `api.accounts` / `api.authentication` | Your EulerStream account, rate limits, API keys and JWTs |

Moderation and sending chat act as a TikTok account, so those calls take either an OAuth access token or a cookie header. OAuth tokens are issued by the TikTok OAuth routes, which are part of [`TikTokApiSdk`](https://pypi.org/project/TikTokApiSdk/).

Per-endpoint Python examples for every operation are in the [EulerStream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text).

## Advanced usage

Customize the underlying `httpx.Client` / `httpx.AsyncClient` (timeouts, proxies, event hooks) through `httpx_args`, or replace it entirely:

```python
import httpx
from TikTokLiveApiSdk import AuthenticatedClient

client = AuthenticatedClient(
    base_url="https://api.eulerstream.com",
    token="YOUR_API_KEY",
    timeout=httpx.Timeout(30),
    httpx_args={"proxy": "http://localhost:8030"},
)
```

See the docstrings on `Client` and `AuthenticatedClient` for every option, including `verify_ssl`, `raise_on_unexpected_status` and `follow_redirects`.

## Which package should I install?

| Package | What it has |
|---|---|
| **`TikTokLiveApiSdk`** | TikTok LIVE only |
| [`TikTokApiSdk`](https://pypi.org/project/TikTokApiSdk/) | TikTok only, without TikTok LIVE |
| [`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/) | The full SDK: both of the above, plus Kick, Twitch, YouTube, Shopee, eBay and Whatnot |

All three work the same way and use the same module and function names, so you can switch by changing the package name in your imports. They share no files, so they can be installed side by side.

## Other languages

The TikTok LIVE API SDK is also available for [Node.js / TypeScript](https://www.npmjs.com/package/tiktok-live-api-sdk), [C# / .NET](https://www.nuget.org/packages/EulerApiSdk), [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) and [Go](https://pkg.go.dev/github.com/EulerStream/TikTok-Live-Api/sdk/go), and anything else can use the language-agnostic WebSocket directly.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text)
- Documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_python_live&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
