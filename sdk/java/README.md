# Euler Stream API SDK for Java: TikTok, TikTok LIVE, Kick, Twitch, YouTube & More

[![Maven Central](https://img.shields.io/maven-central/v/com.eulerstream/euler-api-sdk?color=0274b5)](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`com.eulerstream:euler-api-sdk` is the official Java client for the whole [Euler Stream API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text). One API key and one typed client cover the complete **TikTok API** and **TikTok LIVE API**, plus **Kick, Twitch, YouTube, Shopee, eBay and Whatnot**.

- **TikTok LIVE**: connect to any stream by `@username` for real-time chat messages, gifts, likes, follows, shares, viewer counts and PK battles over a managed WebSocket
- **TikTok**: users, videos, comments, search, sounds, hashtags, OAuth, request signing and captcha solving
- **Every other platform**: live status, room info, viewer counts, and channel or seller profiles

Euler Stream is the managed backend behind [TikTokLiveJava](https://github.com/jwdeveloper/TikTokLiveJava), [TikTokLive](https://github.com/isaackogan/TikTokLive) (Python) and [TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector) (Node.js). The connection to each platform is hosted and maintained for you, so your integration keeps working when a platform changes.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot.

## Installation

Maven:

```xml
<dependency>
    <groupId>com.eulerstream</groupId>
    <artifactId>euler-api-sdk</artifactId>
    <version>1.0.0</version>
</dependency>
```

Gradle:

```groovy
implementation 'com.eulerstream:euler-api-sdk:1.0.0'
```

Requires Java 8+. Check [Maven Central](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) for the latest version. Upgrading from 0.x? See the [changelog](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/CHANGELOG.md) for what changed in 1.0.0.

## Quick start

1. [Create a free EulerStream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first calls:

```java
import com.eulerstream.EulerStreamApiClient;
import com.eulerstream.model.*;

EulerStreamApiClient client = EulerStreamApiClient.builder()
    .apiKey("YOUR_API_KEY")
    .build();

// TikTok API: look up any TikTok user by @username
RetrieveTikTokUserBasicResponse user = client.tikTokUsers().retrieveTikTokUserBasic("tv_asahi_news", null);
System.out.println(user.getUser().getNickname());

// TikTok LIVE API: list the hashtags LIVE streams are grouped under
HashtagListAPIResponse hashtags = client.webcast().retrieveHashtagList(null);
System.out.println(hashtags.getMessage());

// Kick API: a channel's public profile
RetrieveKickUserProfileResponse channel = client.kickLive().retrieveKickUserProfile("xqc");
System.out.println(channel.getUser().getFollowers());
```

Every API group is available as a method on the client (`client.webcast()`, `client.kickLive()`, ...); each generated method also has a `...WithHttpInfo` variant returning `ApiResponse<T>` with the status code and headers, and `client.getApiClient()` exposes the underlying OkHttp-based `ApiClient` for timeouts, proxies and interceptors.

## Supported platforms

The client exposes one typed accessor per API group, generated from the [Euler Stream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text).

| Platform | Accessor | What you can do |
|---|---|---|
| [**TikTok API**](#tiktok-api) | 7 groups | Users, videos, search, OAuth, signing and captchas |
| [**TikTok LIVE API**](#tiktok-live-api) | 10 groups | Rooms, creators, gifts, rankings, alerts and moderation |
| [**Kick LIVE API**](#kick-live-api) | `client.kickLive()` | Channel profiles, live status, viewer count, gift leaderboard |
| [**Twitch LIVE API**](#twitch-live-api) | `client.twitchLive()` | Live status, title, category and viewer count |
| [**YouTube LIVE API**](#youtube-live-api) | `client.youTubeLive()` | Live streams by handle, channel or video |
| [**Whatnot LIVE API**](#whatnot-live-api) | `client.whatnotLive()` | Live shows and seller profiles |
| [**Shopee LIVE API**](#shopee-live-api) | `client.shopeeLive()` | Live feed, live rooms and seller profiles |
| [**eBay LIVE API**](#ebay-live-api) | `client.eBayLive()` | Live events by seller or event ID |

Live room data from Kick, Twitch, YouTube, Whatnot, Shopee and eBay needs a [paid plan](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text). Kick profiles work with a free API key.

### TikTok API

Look up TikTok users, videos, comments, sounds and hashtags, search TikTok, run "Sign in with TikTok", and sign requests or solve captchas for your own automation.

| Accessor | What you can do |
|---|---|
| `client.tikTokUsers()` | Profiles, region, videos, reposts, stories, playlists and the users catalog |
| `client.tikTokVideos()` | Video details, comments, replies, captions and thumbnails |
| `client.tikTokSearch()` | Search videos, users and photos, with autocomplete |
| `client.tikTok()` | Sounds, the videos under a sound or hashtag, and short links |
| `client.tikTokOAuth()` | "Sign in with TikTok" token exchange, introspection, revocation and user info |
| `client.tikTokSigning()` | Sign TikTok web requests and decrypt TikTok payloads |
| `client.captchas()` | Solve puzzle, shapes, icon and whirl captchas |

### TikTok LIVE API

Connect to any TikTok LIVE stream by `@username` for real-time chat messages, gifts, likes, follows, shares, viewer counts and PK battles over a managed WebSocket, and manage the LIVE itself.

| Accessor | What you can do |
|---|---|
| `client.webcast()` | Bulk live checks, LIVE feed, hashtag lists, rankings and activities |
| `client.tikTokLiveAnchors()` | LIVE creators: webcast URL by `@username`, room info / ID / cover, gift gallery, earnings, moderators, LIVE analytics |
| `client.tikTokLiveRooms()` | LIVE rooms by room ID: webcast URL, room info, gifts, rankings, send chat |
| `client.tikTokLiveGifts()` | The gift list, the gift catalog, search and single-gift lookup |
| `client.tikTokLiveRankings()` | Creator leaderboards, rankings and ranking history |
| `client.tikTokLiveEvents()` | Events a creator has scheduled |
| `client.tikTokLiveAgencies()` | TikTok LIVE agency catalog |
| `client.alerts()` / `client.alertTargets()` | LIVE start/end alerts and webhook targets |
| `client.moderation()` | Kicks, bans, mutes, sensitive words and comment toggles |

### Kick LIVE API

Use `client.kickLive()` to look up any Kick channel by its handle: its public profile, whether it is live, how many are watching, and who has gifted the most Kicks.

```java
RetrieveKickRoomInfoResponse kick = client.kickLive().retrieveKickRoomInfo("xqc");
System.out.println(kick.getRoomInfo().getIsLive() + " " + kick.getRoomInfo().getViewerCount());
```

| Method | What it returns |
|---|---|
| `retrieveKickUserProfile` | Name, pictures, links and follower count |
| `retrieveKickUserId` | The channel's permanent numeric ID, with its profile |
| `retrieveKickRoomInfo` | Live status, title, categories, viewer count and stream URL |
| `retrieveKickViewerCount` | How many are watching right now |
| `retrieveKickRoomCover` | Cover picture of the live room, in every size |
| `retrieveKickRoomLeaderboard` | Top gifters of all time, this month and this week |

### Twitch LIVE API

Use `client.twitchLive()` to check whether a Twitch channel is live by its login name, and read its stream title, category, viewer count and start time. An offline channel is a normal answer, not an error.

```java
RetrieveTwitchRoomInfoResponse twitch = client.twitchLive().retrieveTwitchRoomInfo("twitch");
System.out.println(twitch.getRoomInfo().getIsLive() + " " + twitch.getRoomInfo().getViewerCount());
```

| Method | What it returns |
|---|---|
| `retrieveTwitchRoomInfo` | Live status, title, category, viewer count and start time, with the channel's profile |

### YouTube LIVE API

Use `client.youTubeLive()` to look up a YouTube live stream by the channel's `@handle`, the channel ID or the video ID.

```java
RetrieveYouTubeRoomInfoResponse youtube = client.youTubeLive().retrieveYouTubeRoomInfo("@LofiGirl");
System.out.println(youtube.getRoomInfo().getIsLive() + " " + youtube.getRoomInfo().getViewerCount());
```

| Method | What it returns |
|---|---|
| `retrieveYouTubeRoomInfo` | Live or upcoming status, video ID, title, viewer count, start time and channel |

### Whatnot LIVE API

Use `client.whatnotLive()` to follow Whatnot sellers by username: whether their show is live, its title, viewers and categories, and the seller's followers, items sold and rating.

```java
RetrieveWhatnotRoomInfoResponse whatnot = client.whatnotLive().retrieveWhatnotRoomInfo("SELLER_USERNAME");
System.out.println(whatnot.getRoomInfo().getIsLive() + " " + whatnot.getRoomInfo().getViewerCount());
```

| Method | What it returns |
|---|---|
| `retrieveWhatnotRoomInfo` | Live status, title, viewer count, categories and tags, with the seller's profile |

### Shopee LIVE API

Use `client.shopeeLive()` to browse the Shopee LIVE rooms that are on air in a marketplace, or look up a seller by username. Every call takes a region: `TH`, `SG`, `MY`, `ID`, `VN`, `PH`, `TW`, `BR`, `MX`, `CL` or `CO`.

```java
RetrieveShopeeFeedResponse shopee = client.shopeeLive().retrieveShopeeFeed(ShopeeRegion.SG, null, null);
System.out.println(shopee.getResponse().getItems().size());
```

| Method | What it returns |
|---|---|
| `retrieveShopeeFeed` | Rooms that are live right now, with their seller and share links |
| `retrieveShopeeRoomInfo` | A seller's room: live status, title, cover, viewer and item counts, stream URLs |
| `retrieveShopeeUserId` | A seller's numeric ID and public profile |

### eBay LIVE API

Use `client.eBayLive()` to find a seller's current eBay Live event by username, or read any event by its ID. Every call takes a region: `US`, `GB`, `CA`, `AU`, `FR`, `DE`, `IT` or `ES`.

```java
RetrieveEbayUserRoomInfoResponse ebay = client.eBayLive().retrieveEbayUserRoomInfo(EbayRegion.US, "SELLER_USERNAME");
System.out.println(ebay.getRoomInfo().getIsLive() + " " + ebay.getRoomInfo().getViewerCount());
```

| Method | What it returns |
|---|---|
| `retrieveEbayUserRoomInfo` | The seller's current live event, with their profile |
| `retrieveEbayUserId` | The event ID of the seller's current live event |
| `retrieveEbayRoomInfo` | Any event by ID: live status, title, state, categories, viewer counts and playback URLs |

### Your Euler Stream account

| Accessor | What you can do |
|---|---|
| `client.accounts()` / `client.authentication()` | Account details, rate limits, API keys and JWTs |
| `client.spiral()` | Your open Spiral connections and the rooms they are in. Spiral delivers LIVE events from every platform in real time |
| `client.tikTokWebSocketApi()` | Your TikTok LIVE cloud WebSocket connections and their state |
| `client.analytics()` | API usage analytics |

Per-endpoint Java examples for every operation are in the [Euler Stream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text).

## What you can build

- **TikTok LIVE overlays, alerts and chatbots** driven by real-time chat, gifts, likes and follows
- **TikTok LIVE games** and Minecraft / Spigot plugins controlled by chat commands or gifts
- **Multi-platform live monitoring**: "is this creator live?" checks and viewer counts across TikTok, Kick, Twitch and YouTube
- **Live shopping tools** that follow Shopee, eBay Live, Whatnot and TikTok LIVE sellers
- **Creator databases and dashboards** that combine profiles, follower counts and stream data from several platforms
- **TikTok data tools** built on users, videos, comments, search, sounds and hashtags

## Other languages

Euler Stream also has full SDKs for Node.js / TypeScript ([`@eulerstream/euler-api-sdk`](https://www.npmjs.com/package/@eulerstream/euler-api-sdk)), Python ([`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/)), [C# / .NET](https://www.nuget.org/packages/EulerApiSdk) and [Go](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler). Smaller packages with only TikTok or only TikTok LIVE exist for Node.js ([`tiktok-api-sdk`](https://www.npmjs.com/package/tiktok-api-sdk), [`tiktok-live-api-sdk`](https://www.npmjs.com/package/tiktok-live-api-sdk)) and Python ([`TikTokApiSdk`](https://pypi.org/project/TikTokApiSdk/), [`TikTokLiveApiSdk`](https://pypi.org/project/TikTokLiveApiSdk/)). Anything else can call the API over plain HTTP.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text)
- Documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_java&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
