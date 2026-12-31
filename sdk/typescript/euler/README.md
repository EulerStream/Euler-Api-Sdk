# Euler Stream API SDK for Node.js & TypeScript

[![npm version](https://img.shields.io/npm/v/@eulerstream/euler-api-sdk?color=0274b5)](https://www.npmjs.com/package/@eulerstream/euler-api-sdk)
[![npm downloads](https://img.shields.io/npm/dm/@eulerstream/euler-api-sdk)](https://www.npmjs.com/package/@eulerstream/euler-api-sdk)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`@eulerstream/euler-api-sdk` is the official Node.js / TypeScript client for the whole [Euler Stream API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text). One API key and one typed client cover **TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot**: check who is live, read room info and viewer counts, look up creators and sellers, search TikTok, and manage LIVE alerts and moderation.

Euler Stream hosts and maintains the connection to each platform, so you write against one API instead of one per platform.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot.

## Installation

```bash
npm install @eulerstream/euler-api-sdk
# or
pnpm add @eulerstream/euler-api-sdk
# or
yarn add @eulerstream/euler-api-sdk
```

Requires Node.js 18+. Ships ESM with bundled TypeScript declarations.

## Quick start

1. [Create a free Euler Stream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first calls:

```ts
import EulerApiSdk from "@eulerstream/euler-api-sdk";

const client = new EulerApiSdk({ apiKey: "YOUR_API_KEY" });

// TikTok API: look up any TikTok user by @username
const tiktok = await client.tikTokUsers.retrieveTikTokUserBasic("tv_asahi_news");
console.log(tiktok.data.user?.nickname);

// Kick API: a channel's public profile
const kick = await client.kickLive.retrieveKickUserProfile("xqc");
console.log(kick.data.user?.followers);
```

Every method returns an Axios response (`res.status`, `res.data`, `res.headers`). The client defaults to `https://api.eulerstream.com`; pass `basePath` to override it.

## Supported platforms

The client exposes one typed property per API group, generated from the [Euler Stream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text).

| Platform | Property | What you can do |
|---|---|---|
| [**Kick LIVE API**](#kick-live-api) | `client.kickLive` | Channel profiles, live status, viewer count, gift leaderboard |
| [**Twitch LIVE API**](#twitch-live-api) | `client.twitchLive` | Live status, title, category and viewer count |
| [**YouTube LIVE API**](#youtube-live-api) | `client.youTubeLive` | Live streams by handle, channel or video |
| [**Whatnot LIVE API**](#whatnot-live-api) | `client.whatnotLive` | Live shows and seller profiles |
| [**Shopee LIVE API**](#shopee-live-api) | `client.shopeeLive` | Live feed, live rooms and seller profiles |
| [**eBay LIVE API**](#ebay-live-api) | `client.eBayLive` | Live events by seller or event ID |
| [**TikTok API**](#tiktok-api) | 7 groups | Users, videos, search, OAuth, signing and captchas |
| [**TikTok LIVE API**](#tiktok-live-api) | 10 groups | Rooms, creators, gifts, rankings, alerts and moderation |

Live room data from Kick, Twitch, YouTube, Whatnot, Shopee and eBay needs a [paid plan](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text). Kick profiles work with a free API key.

### Kick LIVE API

Use `client.kickLive` to look up any Kick channel by its handle: its public profile, whether it is live, how many are watching, and who has gifted the most Kicks.

```ts
const kick = await client.kickLive.retrieveKickRoomInfo("xqc");
console.log(kick.data.room_info?.is_live, kick.data.room_info?.viewer_count);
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

Use `client.twitchLive` to check whether a Twitch channel is live by its login name, and read its stream title, category, viewer count and start time. An offline channel is a normal answer, not an error.

```ts
const twitch = await client.twitchLive.retrieveTwitchRoomInfo("twitch");
console.log(twitch.data.room_info?.is_live, twitch.data.room_info?.viewer_count);
```

| Method | What it returns |
|---|---|
| `retrieveTwitchRoomInfo` | Live status, title, category, viewer count and start time, with the channel's profile |

### YouTube LIVE API

Use `client.youTubeLive` to look up a YouTube live stream by the channel's `@handle`, the channel ID or the video ID.

```ts
const youtube = await client.youTubeLive.retrieveYouTubeRoomInfo("@LofiGirl");
console.log(youtube.data.room_info?.is_live, youtube.data.room_info?.viewer_count);
```

| Method | What it returns |
|---|---|
| `retrieveYouTubeRoomInfo` | Live or upcoming status, video ID, title, viewer count, start time and channel |

### Whatnot LIVE API

Use `client.whatnotLive` to follow Whatnot sellers by username: whether their show is live, its title, viewers and categories, and the seller's followers, items sold and rating.

```ts
const whatnot = await client.whatnotLive.retrieveWhatnotRoomInfo("SELLER_USERNAME");
console.log(whatnot.data.room_info?.is_live, whatnot.data.room_info?.viewer_count);
```

| Method | What it returns |
|---|---|
| `retrieveWhatnotRoomInfo` | Live status, title, viewer count, categories and tags, with the seller's profile |

### Shopee LIVE API

Use `client.shopeeLive` to browse the Shopee LIVE rooms that are on air in a marketplace, or look up a seller by username. Every call takes a region: `TH`, `SG`, `MY`, `ID`, `VN`, `PH`, `TW`, `BR`, `MX`, `CL` or `CO`.

```ts
const shopee = await client.shopeeLive.retrieveShopeeFeed("SG");
console.log(shopee.data.response?.items.length);
```

| Method | What it returns |
|---|---|
| `retrieveShopeeFeed` | Rooms that are live right now, with their seller and share links |
| `retrieveShopeeRoomInfo` | A seller's room: live status, title, cover, viewer and item counts, stream URLs |
| `retrieveShopeeUserId` | A seller's numeric ID and public profile |

### eBay LIVE API

Use `client.eBayLive` to find a seller's current eBay Live event by username, or read any event by its ID. Every call takes a region: `US`, `GB`, `CA`, `AU`, `FR`, `DE`, `IT` or `ES`.

```ts
const ebay = await client.eBayLive.retrieveEbayUserRoomInfo("US", "SELLER_USERNAME");
console.log(ebay.data.room_info?.is_live, ebay.data.room_info?.viewer_count);
```

| Method | What it returns |
|---|---|
| `retrieveEbayUserRoomInfo` | The seller's current live event, with their profile |
| `retrieveEbayUserId` | The event ID of the seller's current live event |
| `retrieveEbayRoomInfo` | Any event by ID: live status, title, state, categories, viewer counts and playback URLs |

### TikTok API

Look up TikTok users, videos, comments, sounds and hashtags, search TikTok, run "Sign in with TikTok", and sign requests or solve captchas for your own automation.

| Property | What you can do |
|---|---|
| `client.tikTokUsers` | Profiles, region, videos, reposts, stories, playlists and the users catalog |
| `client.tikTokVideos` | Video details, comments, replies, captions and thumbnails |
| `client.tikTokSearch` | Search videos, users and photos, with autocomplete |
| `client.tikTok` | Sounds, the videos under a sound or hashtag, and short links |
| `client.tikTokOAuth` | "Sign in with TikTok" token exchange, introspection, revocation and user info |
| `client.signing` | Sign TikTok web requests and decrypt TikTok payloads |
| `client.captchas` | Solve puzzle, shapes, icon and whirl captchas |

### TikTok LIVE API

Connect to any TikTok LIVE stream by `@username` for real-time chat messages, gifts, likes, follows, shares, viewer counts and PK battles over a managed WebSocket, and manage the LIVE itself.

| Property | What you can do |
|---|---|
| `client.webcast` | Bulk live checks, LIVE feed, hashtag lists, rankings and activities |
| `client.anchors` | LIVE creators: webcast URL by `@username`, room info / ID / cover, gift gallery, earnings, moderators, LIVE analytics |
| `client.rooms` | LIVE rooms by room ID: webcast URL, room info, gifts, rankings, send chat |
| `client.gifts` | The gift list, the gift catalog, search and single-gift lookup |
| `client.rankings` | Creator leaderboards, rankings and ranking history |
| `client.tikTokLiveEvents` | Events a creator has scheduled |
| `client.agencies` | TikTok LIVE agency catalog |
| `client.alerts` / `client.alertTargets` | LIVE start/end alerts and webhook targets |
| `client.moderation` | Kicks, bans, mutes, sensitive words and comment toggles |

### Your Euler Stream account

| Property | What you can do |
|---|---|
| `client.accounts` / `client.authentication` | Account details, rate limits, API keys and JWTs |
| `client.spiral` | Your open Spiral connections and the rooms they are in. Spiral delivers LIVE events from every platform in real time |
| `client.tikTokWebSocketAPI` | Your TikTok LIVE cloud WebSocket connections and their state |
| `client.analytics` | API usage analytics |

Per-endpoint TypeScript examples for every operation are in the [Euler Stream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text).

## What you can build

- **Multi-platform live monitoring**: "is this creator live?" checks and viewer counts across TikTok, Kick, Twitch and YouTube
- **Live shopping tools** that follow Shopee, eBay Live, Whatnot and TikTok LIVE sellers
- **Creator databases and dashboards** that combine profiles, follower counts and stream data from several platforms
- **Stream overlays, alerts and chatbots** for TikTok LIVE, with gifts, rankings and moderation
- **Data pipelines** that use one client and one API key instead of a scraper per platform

## Which package should I install?

| Package | What it has |
|---|---|
| **`@eulerstream/euler-api-sdk`** | Everything: every platform and every route |
| [`tiktok-api-sdk`](https://www.npmjs.com/package/tiktok-api-sdk) | TikTok only, without TikTok LIVE |
| [`tiktok-live-api-sdk`](https://www.npmjs.com/package/tiktok-live-api-sdk) | TikTok LIVE only |

All three work the same way and use the same property and method names, so you can switch by changing the import. If you are unsure, install this one.

## Other languages

Euler Stream also has SDKs for [Python](https://pypi.org/project/EulerApiSdk/), [C# / .NET](https://www.nuget.org/packages/EulerApiSdk), [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) and [Go](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler), and anything else can call the API over plain HTTP.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text)
- Documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_typescript&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
