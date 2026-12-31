# Euler Stream API SDK for C# / .NET: TikTok, TikTok LIVE, Kick, Twitch, YouTube & More

[![NuGet version](https://img.shields.io/nuget/v/EulerApiSdk?color=0274b5)](https://www.nuget.org/packages/EulerApiSdk)
[![NuGet downloads](https://img.shields.io/nuget/dt/EulerApiSdk)](https://www.nuget.org/packages/EulerApiSdk)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`EulerApiSdk` is the official C# / .NET client for the whole [Euler Stream API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text). One API key and one typed client cover the complete **TikTok API** and **TikTok LIVE API**, plus **Kick, Twitch, YouTube, Shopee, eBay and Whatnot**.

- **TikTok LIVE**: connect to any stream by `@username` for real-time chat messages, gifts, likes, follows, shares, viewer counts and PK battles over a managed WebSocket
- **TikTok**: users, videos, comments, search, sounds, hashtags, OAuth, request signing and captcha solving
- **Every other platform**: live status, room info, viewer counts, and channel or seller profiles

Euler Stream is the managed backend behind [TikTokLiveSharp](https://github.com/frankvHoof93/TikTokLiveSharp) (C# / Unity), [TikTokLive](https://github.com/isaackogan/TikTokLive) (Python) and [TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector) (Node.js). The connection to each platform is hosted and maintained for you, so your integration keeps working when a platform changes.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot.

## Installation

```bash
dotnet add package EulerApiSdk
```

Or in the Package Manager console: `Install-Package EulerApiSdk`. Targets .NET 8.0 with nullable reference types enabled.

## Quick start

1. [Create a free EulerStream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first calls:

```csharp
using EulerApiSdk;
using EulerApiSdk.Client;
using EulerApiSdk.Model;

using var client = new EulerStreamApiClient(host => host.AddTokens(new[]
{
    // Your key goes in the x-api-key header.
    new ApiKeyToken("YOUR_API_KEY", ClientUtils.ApiKeyHeader.X_api_key, prefix: ""),
    // The generated client also resolves tokens for the query-string and JWT
    // auth schemes on every call; empty placeholders satisfy it and the API ignores them.
    new ApiKeyToken("", ClientUtils.ApiKeyHeader.ApiKey, prefix: ""),
    new ApiKeyToken("", ClientUtils.ApiKeyHeader.X_jwt_key, prefix: ""),
}));

// TikTok API: look up any TikTok user by @username
var user = await client.TikTokUsers.RetrieveTikTokUserBasicAsync("tv_asahi_news");
Console.WriteLine(user.Ok()?.User?.Nickname);

// TikTok LIVE API: list the hashtags LIVE streams are grouped under
var hashtags = await client.Webcast.RetrieveHashtagListAsync();
Console.WriteLine(hashtags.Ok()?.Message);

// Kick API: a channel's public profile
var channel = await client.KickLive.RetrieveKickUserProfileAsync("xqc");
Console.WriteLine(channel.Ok()?.User?.Followers);

// Business plan: fetch the TikTok LIVE WebSocket URL straight from the creator's @username
var webcast = await client.TikTokLiveAnchors.FetchWebcastURLByUniqueIdAsync("tv_asahi_news");
```

`EulerStreamApiClient` wires the generated API classes up with `Microsoft.Extensions.DependencyInjection` and `IHttpClientFactory`. Pass `baseAddress:` to point it at another server, and use the `configure` callback to customise HTTP clients, retry policies (Polly) or logging. Every response exposes `IsOk` / `Ok()` plus typed accessors for the documented error statuses.

## Supported platforms

The client exposes one typed property per API group, generated from the [Euler Stream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text).

| Platform | Property | What you can do |
|---|---|---|
| [**TikTok API**](#tiktok-api) | 7 groups | Users, videos, search, OAuth, signing and captchas |
| [**TikTok LIVE API**](#tiktok-live-api) | 10 groups | Rooms, creators, gifts, rankings, alerts and moderation |
| [**Kick LIVE API**](#kick-live-api) | `client.KickLive` | Channel profiles, live status, viewer count, gift leaderboard |
| [**Twitch LIVE API**](#twitch-live-api) | `client.TwitchLive` | Live status, title, category and viewer count |
| [**YouTube LIVE API**](#youtube-live-api) | `client.YouTubeLive` | Live streams by handle, channel or video |
| [**Whatnot LIVE API**](#whatnot-live-api) | `client.WhatnotLive` | Live shows and seller profiles |
| [**Shopee LIVE API**](#shopee-live-api) | `client.ShopeeLive` | Live feed, live rooms and seller profiles |
| [**eBay LIVE API**](#ebay-live-api) | `client.EBayLive` | Live events by seller or event ID |

Live room data from Kick, Twitch, YouTube, Whatnot, Shopee and eBay needs a [paid plan](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text). Kick profiles work with a free API key.

### TikTok API

Look up TikTok users, videos, comments, sounds and hashtags, search TikTok, run "Sign in with TikTok", and sign requests or solve captchas for your own automation.

| Property | What you can do |
|---|---|
| `client.TikTokUsers` | Profiles, region, videos, reposts, stories, playlists and the users catalog |
| `client.TikTokVideos` | Video details, comments, replies, captions and thumbnails |
| `client.TikTokSearch` | Search videos, users and photos, with autocomplete |
| `client.TikTok` | Sounds, the videos under a sound or hashtag, and short links |
| `client.TikTokOAuth` | "Sign in with TikTok" token exchange, introspection, revocation and user info |
| `client.TikTokSigning` | Sign TikTok web requests and decrypt TikTok payloads |
| `client.Captchas` | Solve puzzle, shapes, icon and whirl captchas |

### TikTok LIVE API

Connect to any TikTok LIVE stream by `@username` for real-time chat messages, gifts, likes, follows, shares, viewer counts and PK battles over a managed WebSocket, and manage the LIVE itself.

| Property | What you can do |
|---|---|
| `client.Webcast` | Bulk live checks, LIVE feed, hashtag lists, rankings and activities |
| `client.TikTokLiveAnchors` | LIVE creators: webcast URL by `@username`, room info / ID / cover, gift gallery, earnings, moderators, LIVE analytics |
| `client.TikTokLiveRooms` | LIVE rooms by room ID: webcast URL, room info, gifts, rankings, send chat |
| `client.TikTokLiveGifts` | The gift list, the gift catalog, search and single-gift lookup |
| `client.TikTokLiveRankings` | Creator leaderboards, rankings and ranking history |
| `client.TikTokLiveEvents` | Events a creator has scheduled |
| `client.TikTokLiveAgencies` | TikTok LIVE agency catalog |
| `client.Alerts` / `client.AlertTargets` | LIVE start/end alerts and webhook targets |
| `client.Moderation` | Kicks, bans, mutes, sensitive words and comment toggles |

### Kick LIVE API

Use `client.KickLive` to look up any Kick channel by its handle: its public profile, whether it is live, how many are watching, and who has gifted the most Kicks.

```csharp
var kick = await client.KickLive.RetrieveKickRoomInfoAsync("xqc");
Console.WriteLine($"{kick.Ok()?.RoomInfo?.IsLive} {kick.Ok()?.RoomInfo?.ViewerCount}");
```

| Method | What it returns |
|---|---|
| `RetrieveKickUserProfileAsync` | Name, pictures, links and follower count |
| `RetrieveKickUserIdAsync` | The channel's permanent numeric ID, with its profile |
| `RetrieveKickRoomInfoAsync` | Live status, title, categories, viewer count and stream URL |
| `RetrieveKickViewerCountAsync` | How many are watching right now |
| `RetrieveKickRoomCoverAsync` | Cover picture of the live room, in every size |
| `RetrieveKickRoomLeaderboardAsync` | Top gifters of all time, this month and this week |

### Twitch LIVE API

Use `client.TwitchLive` to check whether a Twitch channel is live by its login name, and read its stream title, category, viewer count and start time. An offline channel is a normal answer, not an error.

```csharp
var twitch = await client.TwitchLive.RetrieveTwitchRoomInfoAsync("twitch");
Console.WriteLine($"{twitch.Ok()?.RoomInfo?.IsLive} {twitch.Ok()?.RoomInfo?.ViewerCount}");
```

| Method | What it returns |
|---|---|
| `RetrieveTwitchRoomInfoAsync` | Live status, title, category, viewer count and start time, with the channel's profile |

### YouTube LIVE API

Use `client.YouTubeLive` to look up a YouTube live stream by the channel's `@handle`, the channel ID or the video ID.

```csharp
var youtube = await client.YouTubeLive.RetrieveYouTubeRoomInfoAsync("@LofiGirl");
Console.WriteLine($"{youtube.Ok()?.RoomInfo?.IsLive} {youtube.Ok()?.RoomInfo?.ViewerCount}");
```

| Method | What it returns |
|---|---|
| `RetrieveYouTubeRoomInfoAsync` | Live or upcoming status, video ID, title, viewer count, start time and channel |

### Whatnot LIVE API

Use `client.WhatnotLive` to follow Whatnot sellers by username: whether their show is live, its title, viewers and categories, and the seller's followers, items sold and rating.

```csharp
var whatnot = await client.WhatnotLive.RetrieveWhatnotRoomInfoAsync("SELLER_USERNAME");
Console.WriteLine($"{whatnot.Ok()?.RoomInfo?.IsLive} {whatnot.Ok()?.RoomInfo?.ViewerCount}");
```

| Method | What it returns |
|---|---|
| `RetrieveWhatnotRoomInfoAsync` | Live status, title, viewer count, categories and tags, with the seller's profile |

### Shopee LIVE API

Use `client.ShopeeLive` to browse the Shopee LIVE rooms that are on air in a marketplace, or look up a seller by username. Every call takes a region: `TH`, `SG`, `MY`, `ID`, `VN`, `PH`, `TW`, `BR`, `MX`, `CL` or `CO`.

```csharp
var shopee = await client.ShopeeLive.RetrieveShopeeFeedAsync(ShopeeRegion.SG);
Console.WriteLine(shopee.Ok()?.Response?.Items.Count);
```

| Method | What it returns |
|---|---|
| `RetrieveShopeeFeedAsync` | Rooms that are live right now, with their seller and share links |
| `RetrieveShopeeRoomInfoAsync` | A seller's room: live status, title, cover, viewer and item counts, stream URLs |
| `RetrieveShopeeUserIdAsync` | A seller's numeric ID and public profile |

### eBay LIVE API

Use `client.EBayLive` to find a seller's current eBay Live event by username, or read any event by its ID. Every call takes a region: `US`, `GB`, `CA`, `AU`, `FR`, `DE`, `IT` or `ES`.

```csharp
var ebay = await client.EBayLive.RetrieveEbayUserRoomInfoAsync(EbayRegion.US, "SELLER_USERNAME");
Console.WriteLine($"{ebay.Ok()?.RoomInfo?.IsLive} {ebay.Ok()?.RoomInfo?.ViewerCount}");
```

| Method | What it returns |
|---|---|
| `RetrieveEbayUserRoomInfoAsync` | The seller's current live event, with their profile |
| `RetrieveEbayUserIdAsync` | The event ID of the seller's current live event |
| `RetrieveEbayRoomInfoAsync` | Any event by ID: live status, title, state, categories, viewer counts and playback URLs |

### Your Euler Stream account

| Property | What you can do |
|---|---|
| `client.Accounts` / `client.Authentication` | Account details, rate limits, API keys and JWTs |
| `client.Spiral` | Your open Spiral connections and the rooms they are in. Spiral delivers LIVE events from every platform in real time |
| `client.TikTokWebSocketAPI` | Your TikTok LIVE cloud WebSocket connections and their state |
| `client.Analytics` | API usage analytics |

Per-endpoint C# examples for every operation are in the [Euler Stream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text).

## What you can build

- **TikTok LIVE overlays, alerts and chatbots** driven by real-time chat, gifts, likes and follows
- **TikTok LIVE games** in Unity or Godot, controlled by chat commands or gifts
- **Multi-platform live monitoring**: "is this creator live?" checks and viewer counts across TikTok, Kick, Twitch and YouTube
- **Live shopping tools** that follow Shopee, eBay Live, Whatnot and TikTok LIVE sellers
- **Creator databases and dashboards** that combine profiles, follower counts and stream data from several platforms
- **TikTok data tools** built on users, videos, comments, search, sounds and hashtags

## Other languages

Euler Stream also has full SDKs for Node.js / TypeScript ([`@eulerstream/euler-api-sdk`](https://www.npmjs.com/package/@eulerstream/euler-api-sdk)), Python ([`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/)), [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) and [Go](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler). Smaller packages with only TikTok or only TikTok LIVE exist for Node.js ([`tiktok-api-sdk`](https://www.npmjs.com/package/tiktok-api-sdk), [`tiktok-live-api-sdk`](https://www.npmjs.com/package/tiktok-live-api-sdk)) and Python ([`TikTokApiSdk`](https://pypi.org/project/TikTokApiSdk/), [`TikTokLiveApiSdk`](https://pypi.org/project/TikTokLiveApiSdk/)). Anything else can call the API over plain HTTP.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text)
- Documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_csharp&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
