# Euler Stream API SDK: TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay & Whatnot (Unofficial)

The official SDKs for the [Euler Stream API](https://www.eulerstream.com/?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text): one API key and one typed client for **TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot**. Check who is live, read room info and viewer counts, look up creators and sellers, search TikTok, and receive TikTok LIVE chat, gifts, likes and follows in real time. Available for Node.js/TypeScript, Python, C#, Java and Go. Powered by [Euler Stream](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text), the managed backend behind the popular [`TikTokLive`](https://github.com/isaackogan/TikTokLive) library.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot.

[![Stars](https://img.shields.io/github/stars/EulerStream/Euler-Api-Sdk?style=flat&color=0274b5)](https://github.com/EulerStream/Euler-Api-Sdk)
[![Issues](https://img.shields.io/github/issues/EulerStream/Euler-Api-Sdk)](https://github.com/EulerStream/Euler-Api-Sdk/issues)
[![Patrons](https://www.eulerstream.com/api/pips/patrons?v=002)](https://www.eulerstream.com/?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_badge)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

> Updated for 2026. One API for every platform, hosted and kept working when a platform changes. No signature code to maintain, no protobuf parsing, no reverse engineering on your side.

---

## Contents

- [Supported Platforms](#supported-platforms)
- [Why Euler Stream](#why-euler-stream)
- [SDKs & Supported Languages](#sdks--supported-languages)
- [Quick Start](#quick-start)
- [Common Use Cases](#common-use-cases)
- [Community Libraries](#community-libraries)
- [Plans & Pricing](#plans--pricing)
- [CI / Release Pipeline](#ci--release-pipeline)
- [FAQ](#faq)
- [Enterprise](#enterprise)
- [Community](#community)
- [License](#license)

---

## Supported Platforms

| Platform | What you get |
|---|---|
| [**TikTok API**](#tiktok-api) | Users, videos, comments, search, sounds, hashtags, OAuth, request signing and captcha solving |
| [**TikTok LIVE API**](#tiktok-live-api) | Real-time LIVE events, rooms, creators, gifts, rankings, alerts, moderation and agencies |
| [**Kick LIVE API**](#kick-live-api) | Channel profiles, live status, viewer count and gift leaderboard |
| [**Twitch LIVE API**](#twitch-live-api) | Live status, title, category and viewer count |
| [**YouTube LIVE API**](#youtube-live-api) | Live streams by handle, channel or video |
| [**Shopee LIVE API**](#shopee-live-api) | Live feed, live rooms and seller profiles |
| [**eBay LIVE API**](#ebay-live-api) | Live events by seller or event ID |
| [**Whatnot LIVE API**](#whatnot-live-api) | Live shows and seller profiles |

Every route is in the full SDK for each language. The TypeScript, Python and Go SDKs also come as [smaller packages](#sdks--supported-languages) with only TikTok or only TikTok LIVE. Full documentation and the interactive OpenAPI spec are at [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text).

### TikTok API

| | What you get |
|---|---|
| **Users** | Public profiles by `@username` or ID, a creator's videos, reposts, stories and playlists, and a searchable users catalog |
| **Videos** | Video details, comments, replies, captions and thumbnails by video ID |
| **Search** | TikTok videos, users and photos, with autocomplete suggestions |
| **Sounds and hashtags** | A sound's details, and the videos under a sound or a hashtag |
| **OAuth** | Token exchange, introspection, revocation and user info for "Sign in with TikTok" flows |
| **Request signing** | Sign TikTok web requests and decrypt TikTok payloads through the API |
| **Captchas** | Puzzle, shapes, icon and whirl captcha solvers |

### TikTok LIVE API

Connect to any TikTok LIVE stream by `@username` and receive every event over a single managed WebSocket:

- **Chat messages**: live comments from viewers
- **Gifts**: gift name, diamond count, combo/streak data
- **Likes**: like events and running like totals
- **Follows and shares**: new followers and stream shares
- **Member / join**: viewers entering the room
- **Viewer count**: live and peak viewer counts, room user stats
- **Subscribe**: new subscriptions
- **PK battles**: versus battles, scores, and results
- **Room / stream state**: LIVE start, LIVE end, and room info

The REST side covers the gift catalog, room covers and video URLs, bulk live checks, creator leaderboards and rankings, LIVE start/end alerts, agencies, and moderation (bans, mutes, sensitive words, moderator management).

### Kick LIVE API

Look up any Kick channel by its handle: its public profile, whether it is live, how many are watching, and who has gifted the most Kicks.

| Route | What it returns |
|---|---|
| `GET /kick/users/{unique_id}/profile` | Name, pictures, links and follower count |
| `GET /kick/users/{unique_id}/user_id` | The channel's permanent numeric ID |
| `GET /kick/live/users/{unique_id}/room_info` | Live status, title, categories, viewer count and stream URL |
| `GET /kick/live/users/{unique_id}/viewer_count` | How many are watching right now |
| `GET /kick/live/users/{unique_id}/room_cover` | Cover picture of the live room |
| `GET /kick/live/rooms/{room_id}/leaderboard` | Top gifters of all time, this month and this week |

### Twitch LIVE API

Check whether a Twitch channel is live by its login name.

| Route | What it returns |
|---|---|
| `GET /twitch/live/users/{unique_id}/room_info` | Live status, title, category, viewer count and start time, with the channel's profile |

### YouTube LIVE API

Look up a YouTube live stream by the channel's `@handle`, the channel ID or the video ID.

| Route | What it returns |
|---|---|
| `GET /youtube/live/users/{unique_id}/room_info` | Live or upcoming status, video ID, title, viewer count, start time and channel |

### Shopee LIVE API

Browse the Shopee LIVE rooms that are on air in a marketplace, or look up a seller by username. Covers Thailand, Singapore, Malaysia, Indonesia, Vietnam, the Philippines, Taiwan, Brazil, Mexico, Chile and Colombia.

| Route | What it returns |
|---|---|
| `GET /shopee/{region}/live/feed` | Rooms that are live right now, with their seller and share links |
| `GET /shopee/{region}/live/sellers/{unique_id}/room_info` | A seller's room: live status, title, cover, viewer and item counts, stream URLs |
| `GET /shopee/{region}/sellers/{unique_id}/user_id` | A seller's numeric ID and public profile |

### eBay LIVE API

Find a seller's current eBay Live event by username, or read any event by its ID. Covers the US, UK, Canada, Australia, France, Germany, Italy and Spain.

| Route | What it returns |
|---|---|
| `GET /ebay/{region}/live/users/{unique_id}/room_info` | The seller's current live event, with their profile |
| `GET /ebay/{region}/live/users/{unique_id}/room_id` | The event ID of the seller's current live event |
| `GET /ebay/{region}/live/rooms/{room_id}/room_info` | Any event by ID: live status, title, state, categories, viewer counts and playback URLs |

### Whatnot LIVE API

Follow Whatnot sellers by username.

| Route | What it returns |
|---|---|
| `GET /whatnot/live/users/{unique_id}/room_info` | Live status, title, viewer count and categories, with the seller's followers, items sold and rating |

---

## Why Euler Stream

Every platform has its own endpoints, signatures, captchas and page formats, and several offer no public API for live data at all. Collecting it yourself means a scraper per platform and fixing each one when it breaks. Euler Stream hosts that layer and gives you one API with the same shape everywhere: a creator or seller goes in, and their live room comes out.

It goes deepest on TikTok. TikTok does not publish a public API for reading LIVE stream interaction data (chat, gifts, likes) in real time, and calling TikTok's web endpoints yourself means maintaining request signatures and solving captchas. Euler Stream's managed TikTok API is used in production for creator tools, data pipelines, live overlays, stream alerts, TikTok LIVE games, chatbots and analytics dashboards.

| | Euler Stream | Self-hosted / reverse-engineered |
|---|:---:|:---:|
| TikTok, Kick, Twitch, YouTube, Shopee, eBay and Whatnot in one client | Yes | One library per platform |
| TikTok user and video lookups | Yes | Varies |
| TikTok request signing and captcha solving | Yes | Needs manual upkeep |
| Real-time TikTok LIVE chat, gifts, likes, follows, viewers, PK battles | Yes | Yes |
| Managed WebSocket (your IP never touches TikTok) | Yes | No |
| Keeps working when a platform updates | Yes | Needs manual upkeep |
| Official SDKs in 5 languages | Yes | Varies |
| OAuth, JWT auth, LIVE alerts, moderation routes | Yes | No |
| Free community tier | Yes | Yes |

---

## SDKs & Supported Languages

| Language | Package | Install |
|----------|---------|---------|
| TypeScript / Node.js | [`@eulerstream/euler-api-sdk`](https://www.npmjs.com/package/@eulerstream/euler-api-sdk) (everything) · [`tiktok-api-sdk`](https://www.npmjs.com/package/tiktok-api-sdk) (TikTok API only) · [`tiktok-live-api-sdk`](https://www.npmjs.com/package/tiktok-live-api-sdk) (TikTok LIVE API only) | `npm i @eulerstream/euler-api-sdk`, `npm i tiktok-api-sdk` or `npm i tiktok-live-api-sdk` |
| Python | [`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/) (everything) · [`TikTokApiSdk`](https://pypi.org/project/TikTokApiSdk/) (TikTok API only) · [`TikTokLiveApiSdk`](https://pypi.org/project/TikTokLiveApiSdk/) (TikTok LIVE API only) | `pip install EulerApiSdk`, `pip install TikTokApiSdk` or `pip install TikTokLiveApiSdk` |
| C# / .NET | [`EulerApiSdk`](https://www.nuget.org/packages/EulerApiSdk) | `dotnet add package EulerApiSdk` |
| Java | [`com.eulerstream:euler-api-sdk`](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) | Maven / Gradle |
| Go | [`github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler`](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler) (everything) · [`github.com/EulerStream/TikTok-Live-Api/sdk/go`](https://pkg.go.dev/github.com/EulerStream/TikTok-Live-Api/sdk/go) (TikTok LIVE API only) | `go get github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler` or `go get github.com/EulerStream/TikTok-Live-Api/sdk/go` |

TypeScript, Python and Go come as several packages, so you can install only what you need:

- **Everything**: `@eulerstream/euler-api-sdk` on npm, `EulerApiSdk` on PyPI, `Euler-Api-Sdk/sdk/go/euler` for Go
- **TikTok without LIVE** (users, videos, search, OAuth, request signing and captcha solving): `tiktok-api-sdk` on npm, `TikTokApiSdk` on PyPI
- **TikTok LIVE only**: `tiktok-live-api-sdk` on npm, `TikTokLiveApiSdk` on PyPI, `TikTok-Live-Api/sdk/go` for Go

C# and Java ship everything in one package.

Everything else can use the language-agnostic WebSocket directly. A [payload decoder tool](https://www.eulerstream.com/docs/api/client-sdks/websocket-sdk/decoder?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text) is available for debugging.

---

## Quick Start

1. [Create a free account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Grab your API key from the dashboard
3. Install an SDK and make your first calls

### TypeScript / Node.js

```ts
import EulerApiSdk from "@eulerstream/euler-api-sdk";

const client = new EulerApiSdk({ apiKey: "YOUR_API_KEY" });

// TikTok API: look up any TikTok user by @username
const user = await client.tikTokUsers.retrieveTikTokUserBasic("tv_asahi_news");
console.log(user.data.user?.nickname);

// Kick API: a channel's public profile
const channel = await client.kickLive.retrieveKickUserProfile("xqc");
console.log(channel.data.user?.followers);

// TikTok LIVE API: list the hashtags LIVE streams are grouped under
const hashtags = await client.webcast.retrieveHashtagList();
console.log(hashtags.data.message);

// Business plan: fetch the TikTok LIVE WebSocket URL straight from the creator's @username
const webcast = await client.anchors.fetchWebcastURLByUniqueId("tv_asahi_news");
```

### Python

```python
from EulerApiSdk import AuthenticatedClient
from EulerApiSdk.api.kick_live import retrieve_kick_user_profile
from EulerApiSdk.api.tik_tok_users import retrieve_tik_tok_user_basic
from EulerApiSdk.api.tik_tok_live import retrieve_hashtag_list

client = AuthenticatedClient(base_url="https://api.eulerstream.com", token="YOUR_API_KEY")

with client as c:
    # TikTok API: look up any TikTok user by @username
    user = retrieve_tik_tok_user_basic.sync(unique_id="tv_asahi_news", client=c)
    print(user.user.nickname)

    # Kick API: a channel's public profile
    channel = retrieve_kick_user_profile.sync(unique_id="xqc", client=c)
    print(channel.user.followers)

    # TikTok LIVE API: list the hashtags LIVE streams are grouped under
    hashtags = retrieve_hashtag_list.sync(client=c)
    print(hashtags.message)
```

### Any other language

```bash
curl -H "X-Api-Key: YOUR_API_KEY" https://api.eulerstream.com/kick/users/xqc/profile
```

The TypeScript and Python examples use the full package. With a smaller package the calls are the same apart from the package and client name, such as `TikTokLiveApiSdk` for LIVE only.

Per-language SDK docs: TypeScript ([full SDK](./sdk/typescript/euler/README.md) · [TikTok API](./sdk/typescript/api/README.md) · [TikTok LIVE API](./sdk/typescript/live/README.md)) · Python ([full SDK](./sdk/python/euler/README.md) · [TikTok API](https://pypi.org/project/TikTokApiSdk/) · [TikTok LIVE API](https://pypi.org/project/TikTokLiveApiSdk/)) · [C#](./sdk/csharp/README.md) · [Java](./sdk/java/README.md) · Go ([full SDK](./sdk/go/euler/README.md) · [TikTok LIVE API](./sdk/go/README.md))

---

## Common Use Cases

**Across platforms**

- **Live monitoring**: "is this creator live?" checks and viewer counts across TikTok, Kick, Twitch and YouTube
- **Live shopping**: follow Shopee, eBay Live, Whatnot and TikTok LIVE sellers
- **Creator databases and dashboards**: combine profiles, follower counts and stream data from several platforms
- **Data pipelines**: one client and one API key instead of a scraper per platform

**With the TikTok API**

- **Creator lookups and profile tools**: resolve a `@username` to a public TikTok profile, or search the users catalog
- **Video tools**: fetch TikTok video details, comments, captions and thumbnails by ID
- **Search and discovery**: search TikTok videos, users and photos, or list the videos under a hashtag or a sound
- **"Sign in with TikTok"**: run the OAuth token flow for your own app
- **Scrapers and data pipelines**: sign TikTok web requests through the API instead of maintaining signature code
- **Captcha handling**: solve TikTok puzzle, shapes, icon and whirl captchas in your own automation

**With the TikTok LIVE API**

- **Live stream overlays**: display chat, gifts, and top gifters on screen (OBS, browser sources)
- **Gift & follow alerts**: trigger sounds, animations, or webhooks on events
- **TikTok LIVE games**: build interactive, chat-controlled or gift-controlled live games
- **Chatbots & moderation**: respond to commands and moderate chat in real time
- **Analytics**: track gifts, diamonds, viewer retention, and top supporters
- **Hardware integrations**: anything you can wire up, like a [thermal printer that prints gifts live](https://www.youtube.com/watch?v=dshDn17RqMw)

---

## Community Libraries

Several popular open-source TikTok LIVE libraries integrate with Euler Stream out of the box:

| Library | Language | Repo |
|---------|----------|------|
| TikTok-Live-Connector | Node.js | [zerodytrash/TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector) |
| TikTokLive | Python | [isaackogan/TikTokLive](https://github.com/isaackogan/TikTokLive) |
| TikTokLiveSharp | C# / Unity | [frankvHoof93/TikTokLiveSharp](https://github.com/frankvHoof93/TikTokLiveSharp) |
| TikTokLiveJava | Java | [jwdeveloper/TikTokLiveJava](https://github.com/jwdeveloper/TikTokLiveJava) |
| TikTokLiveRust | Rust | [jwdeveloper/TikTokLiveRust](https://github.com/jwdeveloper/TikTokLiveRust) |
| gotiktoklive | Go | [steampoweredtaco/gotiktoklive](https://github.com/steampoweredtaco/gotiktoklive) |

---

## Plans & Pricing

| | Community | Business | Enterprise |
|---|---|---|---|
| Price | Free, forever | $50 to $250/month (5-day free trial of Business 10K) | Custom |
| Requests / day | 1,500 | 10,000 to 200,000 | 250,000+ |
| LIVE rooms / day | 100 | 1,000 on Business 10K, unlimited above it | Unlimited |
| Cloud WebSockets | 25 | 100 to 1,000 | 1,000+ |
| TikTok LIVE alerts | 5 | 50 to 1,500 | 1,000+ |
| TikTok captchas / day | 10 | 1,000 to 20,000 | 25,000+ |
| TikTok image CDN | Basic | Advanced | Advanced |

Business comes in four sizes, named after their requests per day: 10K, 50K, 100K and 200K. Add-ons extend it with premium routes, the TikTok dataset catalog, priority API requests, signature access and the enterprise servers. See [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text) for current details.

---

## CI / Release Pipeline

SDKs are generated via GitHub Actions from the OpenAPI document committed at [`spec/openapi.json`](./spec/openapi.json). It is the public document the API server emits from its own source (`openapi:emit -- --public` in the `euler-api-server` app), so a release is generated from a reviewed, versioned spec rather than from whatever a running server happens to serve. Refresh it with `scripts/refresh-spec.sh <path-to-euler-api-server-app>`, which also refreshes the private SDK's full document, then commit the result.

For TypeScript, Python and Go, the same spec produces every package: the full one from the full document, and the smaller ones from the subsets declared in [`spec/packages.json`](./spec/packages.json).

| Workflow | Purpose |
|----------|---------|
| Dry Run | Generate and build SDKs without publishing (validation only) |
| Release | Generate, version, and publish to npm / PyPI / NuGet / Maven Central / Go tags |

Releases are triggered manually via the GitHub Actions "Run workflow" button. Nothing publishes automatically on push.

What changed in each release, and how to migrate across a breaking one, is in the [changelog](./CHANGELOG.md).

---

## FAQ

**What is the Euler Stream API?**
An unofficial, managed API for TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot. You call it with one API key, through one of the SDKs above or over plain HTTP.

**Is this an official TikTok, Kick, Twitch or YouTube API?**
No. This is an independent, unofficial third-party project. It is not affiliated with, endorsed by, or connected to TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot. Some of these platforms offer official APIs to approved apps.

**How do I check if a Kick, Twitch or YouTube channel is live?**
Call that platform's `room_info` route with the channel's handle, or the matching method in the full SDK. The answer has `is_live`, the title and the viewer count, in the same fields on every platform.

**Is there an API for Shopee LIVE, eBay Live or Whatnot?**
Yes. The full SDK looks up sellers by username on all three, and lists the Shopee LIVE rooms that are on air in a marketplace.

**How do I look up a TikTok user or video with an API?**
Install any full SDK, or the smaller `tiktok-api-sdk` from npm or `TikTokApiSdk` from PyPI. Add your API key, and call the users or videos client with a `@username` or video ID, as in the Quick Start above.

**Does TikTok have an official LIVE API for chat and gifts?**
No. TikTok does not offer an official public API for reading LIVE stream interaction data (chats, gifts, likes) in real time. Euler Stream's TikTok LIVE API connects to TikTok's LIVE (webcast) service so you can receive these events over a WebSocket.

**How do I read TikTok LIVE chat and gifts in real time?**
Install an SDK above, add your API key, and subscribe to events for any streamer by their `@username`. Chat, gifts, likes, follows, viewer counts, and PK battle events arrive as they happen.

**Should I install the full package or a smaller one?**
The full package (`@eulerstream/euler-api-sdk` on npm, `EulerApiSdk` on PyPI) has everything. The LIVE-only one (`tiktok-live-api-sdk` on npm, `TikTokLiveApiSdk` on PyPI) has only the TikTok LIVE routes, and the TikTok one (`tiktok-api-sdk` on npm, `TikTokApiSdk` on PyPI) has TikTok without LIVE. If you are unsure, install the full package.

**Which languages are supported?**
Node.js/TypeScript, Python, C#, Java, and Go, plus a language-agnostic WebSocket for everything else.

**Is there a free tier?**
Yes. The Community tier is free forever and includes 1,500 requests per day, 100 LIVE rooms per day, 25 cloud WebSockets, and 5 LIVE alerts. Higher limits and additional routes are available on the Business (from $50/month) and Enterprise plans.

---

## Enterprise

<table>
<tr>
    <td><br/><img width="180px" alt="Euler Stream API" src="https://raw.githubusercontent.com/isaackogan/TikTokLive/master/.github/SquareLogo.png"><br/><br/></td>
    <td>
        <a href="https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text">
            <strong>Euler Stream</strong>: a managed API for TikTok, TikTok LIVE and six more platforms, with cloud WebSocket connections, 250,000+ requests/day, LIVE alerts, JWT auth, and dedicated support.
        </a>
        <br/><br/>
        Need custom volume or SLAs? <a href="https://www.eulerstream.com/enterprise-inquiries?utm_source=eulerstream_euler_api_sdk&utm_medium=referral&utm_campaign=readme_text">Schedule a call</a>.
    </td>
</tr>
</table>

---

## Community

Questions, issues, or feedback? Join the [Euler Stream Discord](https://www.eulerstream.com/discord) or open a [GitHub issue](https://github.com/EulerStream/Euler-Api-Sdk/issues).

## License

[MIT](./LICENSE)
