# TikTok API SDK for Python

[![PyPI version](https://img.shields.io/pypi/v/TikTokApiSdk?color=0274b5)](https://pypi.org/project/TikTokApiSdk/)
[![PyPI downloads](https://img.shields.io/pypi/dm/TikTokApiSdk)](https://pypi.org/project/TikTokApiSdk/)
[![Python versions](https://img.shields.io/pypi/pyversions/TikTokApiSdk)](https://pypi.org/project/TikTokApiSdk/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`TikTokApiSdk` is the official Python client for the [EulerStream TikTok API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text). Use one typed TikTok API client, sync or async, to **look up TikTok users, videos, comments, sounds and hashtags**, **search TikTok**, run **TikTok OAuth**, **sign TikTok web requests** and **solve TikTok captchas**.

The TikTok API behind this SDK is hosted by EulerStream, the managed TikTok backend behind [TikTokLive](https://github.com/isaackogan/TikTokLive), the most popular Python library for TikTok LIVE. Request signing and captcha solving are maintained for you, so your integration keeps working when TikTok changes.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok or ByteDance.

**Looking for the full SDK?** This package covers TikTok without TikTok LIVE. [`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/) is the full, unsplit SDK: everything here, plus TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot. Only need TikTok LIVE? Install [`TikTokLiveApiSdk`](https://pypi.org/project/TikTokLiveApiSdk/).

## Installation

```bash
pip install TikTokApiSdk
```

Requires Python 3.11+. Built on [httpx](https://www.python-httpx.org/) and [attrs](https://www.attrs.org/); every endpoint has `sync`, `sync_detailed`, `asyncio` and `asyncio_detailed` variants and ships with full type hints (`py.typed`).

## TikTok API quick start

1. [Create a free EulerStream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first TikTok API calls:

```python
from TikTokApiSdk import AuthenticatedClient
from TikTokApiSdk.api.tik_tok import resolve_tik_tok_short_link
from TikTokApiSdk.api.tik_tok_users import retrieve_tik_tok_user_basic, retrieve_tik_tok_user_videos

client = AuthenticatedClient(base_url="https://api.eulerstream.com", token="YOUR_API_KEY")

with client as c:
    # TikTok users API: look up any TikTok user by @username
    user = retrieve_tik_tok_user_basic.sync(unique_id="tv_asahi_news", client=c)
    print(user.user.nickname)

    # TikTok videos API: a creator's latest videos, newest first
    videos = retrieve_tik_tok_user_videos.sync(unique_id="tv_asahi_news", client=c)
    print(len(videos.videos))

    # TikTok short links: resolve a share link to the full TikTok URL
    link = resolve_tik_tok_short_link.sync(url_query="https://vm.tiktok.com/YOUR_LINK/", client=c)
    print(link.url)
```

The same TikTok API calls with asyncio:

```python
import asyncio
from TikTokApiSdk import AuthenticatedClient
from TikTokApiSdk.api.tik_tok_users import retrieve_tik_tok_user_basic

async def main():
    async with AuthenticatedClient(base_url="https://api.eulerstream.com", token="YOUR_API_KEY") as c:
        user = await retrieve_tik_tok_user_basic.asyncio(unique_id="tv_asahi_news", client=c)
        print(user.user.nickname)

asyncio.run(main())
```

`AuthenticatedClient` sends your key in the `X-Api-Key` header; use `TikTokApiSdk.Client` for the handful of routes that allow anonymous access.

## What the TikTok API covers

Every path/method in the [EulerStream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text) becomes a module under `TikTokApiSdk.api.<group>`, so the SDK always matches the live TikTok API.

| TikTok API | Module | Functions |
|---|---|---|
| **TikTok users API** | `api.tik_tok_users` | `retrieve_tik_tok_user_basic`, `retrieve_tik_tok_user_profile`, `retrieve_tik_tok_user_region`, `retrieve_tik_tok_user_videos`, `retrieve_tik_tok_user_reposts`, `retrieve_tik_tok_user_stories`, `retrieve_tik_tok_user_playlists`, `retrieve_tik_tok_playlist_videos`, `retrieve_tik_tok_user_info`, plus the users catalog (`search_tik_tok_users_catalog`, `retrieve_tik_tok_users_catalog_username`, `retrieve_tik_tok_users_catalog_numeric_id`) |
| **TikTok videos API** | `api.tik_tok_videos` | `retrieve_tik_tok_video_detailed`, `retrieve_tik_tok_video_comments`, `retrieve_tik_tok_video_comment_replies`, `retrieve_tik_tok_video_captions`, `retrieve_tik_tok_video_thumbnail` |
| **TikTok search API** | `api.tik_tok_search` | `search_tik_tok_general`, `search_tik_tok_videos`, `search_tik_tok_users`, `search_tik_tok_photos`, `search_tik_tok_autocomplete` |
| **TikTok sounds API** | `api.tik_tok` | `retrieve_tik_tok_sound`, `retrieve_tik_tok_sound_videos` |
| **TikTok hashtags API** | `api.tik_tok` | `retrieve_tik_tok_tag_videos` |
| **TikTok short links** | `api.tik_tok` | `resolve_tik_tok_short_link`, `resolve_tik_tok_short_link_metadata` |
| **TikTok OAuth** | `api.tik_tok_oauth` | `exchange_token`, `introspect_token`, `revoke_token`, `validate_refresh_token`, `get_user_info`, `get_public_client` |
| **TikTok request signing** | `api.tik_tok_signing` | `sign_tik_tok_url`, plus decryptors for TikTok's encrypted payloads |
| **TikTok captcha solving** | `api.tik_tok_captchas` | `complete_puzzle_captcha`, `complete_shapes_captcha`, `complete_icon_captcha`, `complete_whirl_captcha` |
| **Your account** | `api.accounts` / `api.authentication` / `api.analytics` | Account details, rate limits, API keys, JWTs and usage analytics |

Per-endpoint Python examples for every TikTok API operation are in the [EulerStream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text).

## TikTok LIVE and other platforms

| Package | What it has |
|---|---|
| **`TikTokApiSdk`** | TikTok only, without TikTok LIVE |
| [`TikTokLiveApiSdk`](https://pypi.org/project/TikTokLiveApiSdk/) | TikTok LIVE only: rooms, creators, gifts, rankings, alerts and moderation |
| [`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/) | The full SDK: both of the above, plus Kick, Twitch, YouTube, Shopee, eBay and Whatnot |

All three work the same way and use the same module and function names, so you can switch by changing the package name in your imports. They share no files, so they can be installed side by side.

## What you can build with the TikTok API

- **Creator lookups and profile tools** backed by TikTok user profiles, a creator's videos, reposts, stories and playlists, and the users catalog
- **Video tools** that fetch TikTok video details, comments, replies, captions and thumbnails by ID
- **Search and discovery** across TikTok videos, users and photos, plus the videos under a hashtag or a sound
- **"Sign in with TikTok" flows** using the OAuth token, introspection and revocation routes
- **Scrapers and data pipelines** that sign TikTok web requests through the API instead of maintaining signature code
- **Captcha handling** for your own TikTok automation: puzzle, shapes, icon and whirl solvers

## Advanced usage

Customize the underlying `httpx.Client` / `httpx.AsyncClient` (timeouts, proxies, event hooks) through `httpx_args`, or replace it entirely:

```python
import httpx
from TikTokApiSdk import AuthenticatedClient

client = AuthenticatedClient(
    base_url="https://api.eulerstream.com",
    token="YOUR_API_KEY",
    timeout=httpx.Timeout(30),
    httpx_args={"proxy": "http://localhost:8030"},
)
```

See the docstrings on `Client` and `AuthenticatedClient` for every option, including `verify_ssl`, `raise_on_unexpected_status` and `follow_redirects`.

## Other languages

The TikTok API SDK is also available for [Node.js / TypeScript](https://www.npmjs.com/package/tiktok-api-sdk), [C# / .NET](https://www.nuget.org/packages/EulerApiSdk), [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) and [Go](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler), and anything else can call the TikTok API over plain HTTP.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text)
- TikTok API documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_python_api&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
