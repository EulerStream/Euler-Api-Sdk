# Euler Stream API SDK for Python

[![PyPI version](https://img.shields.io/pypi/v/EulerApiSdk?color=0274b5)](https://pypi.org/project/EulerApiSdk/)
[![PyPI downloads](https://img.shields.io/pypi/dm/EulerApiSdk)](https://pypi.org/project/EulerApiSdk/)
[![Python versions](https://img.shields.io/pypi/pyversions/EulerApiSdk)](https://pypi.org/project/EulerApiSdk/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`EulerApiSdk` is the official Python client for the whole [Euler Stream API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text). One API key and one typed client, sync or async, cover **TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot**: check who is live, read room info and viewer counts, look up creators and sellers, search TikTok, and manage LIVE alerts and moderation.

Euler Stream hosts and maintains the connection to each platform, so you write against one API instead of one per platform.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot.

## Installation

```bash
pip install EulerApiSdk
```

Requires Python 3.11+. Built on [httpx](https://www.python-httpx.org/) and [attrs](https://www.attrs.org/); every endpoint has `sync`, `sync_detailed`, `asyncio` and `asyncio_detailed` variants and ships with full type hints (`py.typed`).

## Quick start

1. [Create a free Euler Stream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first calls:

```python
from EulerApiSdk import AuthenticatedClient
from EulerApiSdk.api.kick_live import retrieve_kick_user_profile
from EulerApiSdk.api.tik_tok_users import retrieve_tik_tok_user_basic

client = AuthenticatedClient(base_url="https://api.eulerstream.com", token="YOUR_API_KEY")

with client as c:
    # TikTok API: look up any TikTok user by @username
    tiktok = retrieve_tik_tok_user_basic.sync(unique_id="tv_asahi_news", client=c)
    print(tiktok.user.nickname)

    # Kick API: a channel's public profile
    kick = retrieve_kick_user_profile.sync(unique_id="xqc", client=c)
    print(kick.user.followers)
```

The same calls with asyncio:

```python
import asyncio
from EulerApiSdk import AuthenticatedClient
from EulerApiSdk.api.kick_live import retrieve_kick_user_profile

async def main():
    async with AuthenticatedClient(base_url="https://api.eulerstream.com", token="YOUR_API_KEY") as c:
        kick = await retrieve_kick_user_profile.asyncio(unique_id="xqc", client=c)
        print(kick.user.followers)

asyncio.run(main())
```

`AuthenticatedClient` sends your key in the `X-Api-Key` header; use `EulerApiSdk.Client` for the handful of routes that allow anonymous access.

## Supported platforms

Every API group is a module under `EulerApiSdk.api`, with one module per endpoint, generated from the [Euler Stream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text).

| Platform | Module | What you can do |
|---|---|---|
| [**Kick LIVE API**](#kick-live-api) | `api.kick_live` | Channel profiles, live status, viewer count, gift leaderboard |
| [**Twitch LIVE API**](#twitch-live-api) | `api.twitch_live` | Live status, title, category and viewer count |
| [**YouTube LIVE API**](#youtube-live-api) | `api.you_tube_live` | Live streams by handle, channel or video |
| [**Whatnot LIVE API**](#whatnot-live-api) | `api.whatnot_live` | Live shows and seller profiles |
| [**Shopee LIVE API**](#shopee-live-api) | `api.shopee_live` | Live feed, live rooms and seller profiles |
| [**eBay LIVE API**](#ebay-live-api) | `api.ebay_live` | Live events by seller or event ID |
| [**TikTok API**](#tiktok-api) | 7 groups | Users, videos, search, OAuth, signing and captchas |
| [**TikTok LIVE API**](#tiktok-live-api) | 10 groups | Rooms, creators, gifts, rankings, alerts and moderation |

Live room data from Kick, Twitch, YouTube, Whatnot, Shopee and eBay needs a [paid plan](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text). Kick profiles work with a free API key.

### Kick LIVE API

Use `api.kick_live` to look up any Kick channel by its handle: its public profile, whether it is live, how many are watching, and who has gifted the most Kicks.

```python
from EulerApiSdk.api.kick_live import retrieve_kick_room_info

kick = retrieve_kick_room_info.sync(unique_id="xqc", client=client)
print(kick.room_info.is_live, kick.room_info.viewer_count)
```

| Function | What it returns |
|---|---|
| `retrieve_kick_user_profile` | Name, pictures, links and follower count |
| `retrieve_kick_user_id` | The channel's permanent numeric ID, with its profile |
| `retrieve_kick_room_info` | Live status, title, categories, viewer count and stream URL |
| `retrieve_kick_viewer_count` | How many are watching right now |
| `retrieve_kick_room_cover` | Cover picture of the live room, in every size |
| `retrieve_kick_room_leaderboard` | Top gifters of all time, this month and this week |

### Twitch LIVE API

Use `api.twitch_live` to check whether a Twitch channel is live by its login name, and read its stream title, category, viewer count and start time. An offline channel is a normal answer, not an error.

```python
from EulerApiSdk.api.twitch_live import retrieve_twitch_room_info

twitch = retrieve_twitch_room_info.sync(unique_id="twitch", client=client)
print(twitch.room_info.is_live, twitch.room_info.viewer_count)
```

| Function | What it returns |
|---|---|
| `retrieve_twitch_room_info` | Live status, title, category, viewer count and start time, with the channel's profile |

### YouTube LIVE API

Use `api.you_tube_live` to look up a YouTube live stream by the channel's `@handle`, the channel ID or the video ID.

```python
from EulerApiSdk.api.you_tube_live import retrieve_you_tube_room_info

youtube = retrieve_you_tube_room_info.sync(unique_id="@LofiGirl", client=client)
print(youtube.room_info.is_live, youtube.room_info.viewer_count)
```

| Function | What it returns |
|---|---|
| `retrieve_you_tube_room_info` | Live or upcoming status, video ID, title, viewer count, start time and channel |

### Whatnot LIVE API

Use `api.whatnot_live` to follow Whatnot sellers by username: whether their show is live, its title, viewers and categories, and the seller's followers, items sold and rating.

```python
from EulerApiSdk.api.whatnot_live import retrieve_whatnot_room_info

whatnot = retrieve_whatnot_room_info.sync(unique_id="SELLER_USERNAME", client=client)
print(whatnot.room_info.is_live, whatnot.room_info.viewer_count)
```

| Function | What it returns |
|---|---|
| `retrieve_whatnot_room_info` | Live status, title, viewer count, categories and tags, with the seller's profile |

### Shopee LIVE API

Use `api.shopee_live` to browse the Shopee LIVE rooms that are on air in a marketplace, or look up a seller by username. Every call takes a region: `TH`, `SG`, `MY`, `ID`, `VN`, `PH`, `TW`, `BR`, `MX`, `CL` or `CO`.

```python
from EulerApiSdk.api.shopee_live import retrieve_shopee_feed
from EulerApiSdk.models import ShopeeRegion

shopee = retrieve_shopee_feed.sync(region=ShopeeRegion.SG, client=client)
print(len(shopee.response.items))
```

| Function | What it returns |
|---|---|
| `retrieve_shopee_feed` | Rooms that are live right now, with their seller and share links |
| `retrieve_shopee_room_info` | A seller's room: live status, title, cover, viewer and item counts, stream URLs |
| `retrieve_shopee_user_id` | A seller's numeric ID and public profile |

### eBay LIVE API

Use `api.ebay_live` to find a seller's current eBay Live event by username, or read any event by its ID. Every call takes a region: `US`, `GB`, `CA`, `AU`, `FR`, `DE`, `IT` or `ES`.

```python
from EulerApiSdk.api.ebay_live import retrieve_ebay_user_room_info
from EulerApiSdk.models import EbayRegion

ebay = retrieve_ebay_user_room_info.sync(region=EbayRegion.US, unique_id="SELLER_USERNAME", client=client)
print(ebay.room_info.is_live, ebay.room_info.viewer_count)
```

| Function | What it returns |
|---|---|
| `retrieve_ebay_user_room_info` | The seller's current live event, with their profile |
| `retrieve_ebay_user_id` | The event ID of the seller's current live event |
| `retrieve_ebay_room_info` | Any event by ID: live status, title, state, categories, viewer counts and playback URLs |

### TikTok API

Look up TikTok users, videos, comments, sounds and hashtags, search TikTok, run "Sign in with TikTok", and sign requests or solve captchas for your own automation.

| Module | What you can do |
|---|---|
| `api.tik_tok_users` | Profiles, region, videos, reposts, stories, playlists and the users catalog |
| `api.tik_tok_videos` | Video details, comments, replies, captions and thumbnails |
| `api.tik_tok_search` | Search videos, users and photos, with autocomplete |
| `api.tik_tok` | Sounds, the videos under a sound or hashtag, and short links |
| `api.tik_tok_oauth` | "Sign in with TikTok" token exchange, introspection, revocation and user info |
| `api.tik_tok_signing` | Sign TikTok web requests and decrypt TikTok payloads |
| `api.tik_tok_captchas` | Solve puzzle, shapes, icon and whirl captchas |

### TikTok LIVE API

Connect to any TikTok LIVE stream by `@username` for real-time chat messages, gifts, likes, follows, shares, viewer counts and PK battles over a managed WebSocket, and manage the LIVE itself.

| Module | What you can do |
|---|---|
| `api.tik_tok_live` | Bulk live checks, LIVE feed, hashtag lists, rankings and activities |
| `api.tik_tok_live_anchors` | LIVE creators: webcast URL by `@username`, room info / ID / cover, gift gallery, earnings, moderators, LIVE analytics |
| `api.tik_tok_live_rooms` | LIVE rooms by room ID: webcast URL, room info, gifts, rankings, send chat |
| `api.tik_tok_live_gifts` | The gift list, the gift catalog, search and single-gift lookup |
| `api.tik_tok_live_rankings` | Creator leaderboards, rankings and ranking history |
| `api.tik_tok_live_events` | Events a creator has scheduled |
| `api.tik_tok_live_agencies` | TikTok LIVE agency catalog |
| `api.tik_tok_live_alerts` / `api.tik_tok_live_alert_targets` | LIVE start/end alerts and webhook targets |
| `api.tik_tok_live_moderation` | Kicks, bans, mutes, sensitive words and comment toggles |

### Your Euler Stream account

| Module | What you can do |
|---|---|
| `api.accounts` / `api.authentication` | Account details, rate limits, API keys and JWTs |
| `api.spiral` | Your open Spiral connections and the rooms they are in. Spiral delivers LIVE events from every platform in real time |
| `api.tik_tok_web_socket_api` | Your TikTok LIVE cloud WebSocket connections and their state |
| `api.analytics` | API usage analytics |

Per-endpoint Python examples for every operation are in the [Euler Stream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text).

## What you can build

- **Multi-platform live monitoring**: "is this creator live?" checks and viewer counts across TikTok, Kick, Twitch and YouTube
- **Live shopping tools** that follow Shopee, eBay Live, Whatnot and TikTok LIVE sellers
- **Creator databases and dashboards** that combine profiles, follower counts and stream data from several platforms
- **Stream overlays, alerts and chatbots** for TikTok LIVE, with gifts, rankings and moderation
- **Data pipelines and notebooks** that use one client and one API key instead of a scraper per platform

## Which package should I install?

| Package | What it has |
|---|---|
| **`EulerApiSdk`** | Everything: every platform and every route |
| [`TikTokApiSdk`](https://pypi.org/project/TikTokApiSdk/) | TikTok only, without TikTok LIVE |
| [`TikTokLiveApiSdk`](https://pypi.org/project/TikTokLiveApiSdk/) | TikTok LIVE only |

All three work the same way and use the same module and function names, so you can switch by changing the import. They share no files, so they can be installed side by side. If you are unsure, install this one.

## Advanced usage

Customize the underlying `httpx.Client` / `httpx.AsyncClient` (timeouts, proxies, event hooks) through `httpx_args`, or replace it entirely:

```python
import httpx
from EulerApiSdk import AuthenticatedClient

client = AuthenticatedClient(
    base_url="https://api.eulerstream.com",
    token="YOUR_API_KEY",
    timeout=httpx.Timeout(30),
    httpx_args={"proxy": "http://localhost:8030"},
)
```

See the docstrings on `Client` and `AuthenticatedClient` for every option, including `verify_ssl`, `raise_on_unexpected_status` and `follow_redirects`.

## Other languages

Euler Stream also has SDKs for [Node.js / TypeScript](https://www.npmjs.com/package/@eulerstream/euler-api-sdk), [C# / .NET](https://www.nuget.org/packages/EulerApiSdk), [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) and [Go](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler), and anything else can call the API over plain HTTP.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text)
- Documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_python&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
