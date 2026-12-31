# Euler Stream API SDK for Go

[![Go Reference](https://pkg.go.dev/badge/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler.svg)](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler` is the official Go client for the whole [Euler Stream API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text). One API key and one typed client cover **TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot**: check who is live, read room info and viewer counts, look up creators and sellers, search TikTok, and manage LIVE alerts and moderation.

Euler Stream hosts and maintains the connection to each platform, so you write against one API instead of one per platform.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok, ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot.

## Installation

```bash
go get github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler
```

Requires Go 1.18+. The module has no dependencies outside the standard library.

## Quick start

1. [Create a free Euler Stream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first calls:

```go
package main

import (
	"context"
	"fmt"

	eulerstream "github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler"
)

func main() {
	ctx := context.Background()
	client := eulerstream.NewEulerStreamClient(eulerstream.WithAPIKey("YOUR_API_KEY"))

	// TikTok API: look up any TikTok user by @username
	tiktok, _, err := client.TikTokUsers.RetrieveTikTokUserBasic(ctx, "tv_asahi_news").Execute()
	if err != nil {
		panic(err)
	}
	user := tiktok.GetUser()
	fmt.Println(user.GetNickname())

	// Kick API: a channel's public profile
	kick, _, err := client.KickLive.RetrieveKickUserProfile(ctx, "xqc").Execute()
	if err != nil {
		panic(err)
	}
	channel := kick.GetUser()
	fmt.Println(channel.GetFollowers())
}
```

Every call returns `(result, *http.Response, error)`. Use `eulerstream.WithHTTPClient` to supply your own `*http.Client` (timeouts, proxies, transports), `eulerstream.WithServerURL` to send requests to another server, and `client.Raw` for the underlying generated `APIClient`.

## Supported platforms

The client exposes one typed field per API group, generated from the [Euler Stream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text).

| Platform | Field | What you can do |
|---|---|---|
| [**Kick LIVE API**](#kick-live-api) | `client.KickLive` | Channel profiles, live status, viewer count, gift leaderboard |
| [**Twitch LIVE API**](#twitch-live-api) | `client.TwitchLive` | Live status, title, category and viewer count |
| [**YouTube LIVE API**](#youtube-live-api) | `client.YouTubeLive` | Live streams by handle, channel or video |
| [**Whatnot LIVE API**](#whatnot-live-api) | `client.WhatnotLive` | Live shows and seller profiles |
| [**Shopee LIVE API**](#shopee-live-api) | `client.ShopeeLive` | Live feed, live rooms and seller profiles |
| [**eBay LIVE API**](#ebay-live-api) | `client.EBayLive` | Live events by seller or event ID |
| [**TikTok API**](#tiktok-api) | 7 groups | Users, videos, search, OAuth, signing and captchas |
| [**TikTok LIVE API**](#tiktok-live-api) | 10 groups | Rooms, creators, gifts, rankings, alerts and moderation |

Live room data from Kick, Twitch, YouTube, Whatnot, Shopee and eBay needs a [paid plan](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text). Kick profiles work with a free API key.

The Shopee and eBay regions come from the generated package, imported as `eulerapi "github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler/generated"`.

### Kick LIVE API

Use `client.KickLive` to look up any Kick channel by its handle: its public profile, whether it is live, how many are watching, and who has gifted the most Kicks.

```go
kick, _, err := client.KickLive.RetrieveKickRoomInfo(ctx, "xqc").Execute()
if err != nil {
	panic(err)
}
room := kick.GetRoomInfo()
fmt.Println(room.GetIsLive(), room.GetViewerCount())
```

| Method | What it returns |
|---|---|
| `RetrieveKickUserProfile` | Name, pictures, links and follower count |
| `RetrieveKickUserId` | The channel's permanent numeric ID, with its profile |
| `RetrieveKickRoomInfo` | Live status, title, categories, viewer count and stream URL |
| `RetrieveKickViewerCount` | How many are watching right now |
| `RetrieveKickRoomCover` | Cover picture of the live room, in every size |
| `RetrieveKickRoomLeaderboard` | Top gifters of all time, this month and this week |

### Twitch LIVE API

Use `client.TwitchLive` to check whether a Twitch channel is live by its login name, and read its stream title, category, viewer count and start time. An offline channel is a normal answer, not an error.

```go
twitch, _, err := client.TwitchLive.RetrieveTwitchRoomInfo(ctx, "twitch").Execute()
if err != nil {
	panic(err)
}
room := twitch.GetRoomInfo()
fmt.Println(room.GetIsLive(), room.GetViewerCount())
```

| Method | What it returns |
|---|---|
| `RetrieveTwitchRoomInfo` | Live status, title, category, viewer count and start time, with the channel's profile |

### YouTube LIVE API

Use `client.YouTubeLive` to look up a YouTube live stream by the channel's `@handle`, the channel ID or the video ID.

```go
youtube, _, err := client.YouTubeLive.RetrieveYouTubeRoomInfo(ctx, "@LofiGirl").Execute()
if err != nil {
	panic(err)
}
room := youtube.GetRoomInfo()
fmt.Println(room.GetIsLive(), room.GetViewerCount())
```

| Method | What it returns |
|---|---|
| `RetrieveYouTubeRoomInfo` | Live or upcoming status, video ID, title, viewer count, start time and channel |

### Whatnot LIVE API

Use `client.WhatnotLive` to follow Whatnot sellers by username: whether their show is live, its title, viewers and categories, and the seller's followers, items sold and rating.

```go
whatnot, _, err := client.WhatnotLive.RetrieveWhatnotRoomInfo(ctx, "SELLER_USERNAME").Execute()
if err != nil {
	panic(err)
}
room := whatnot.GetRoomInfo()
fmt.Println(room.GetIsLive(), room.GetViewerCount())
```

| Method | What it returns |
|---|---|
| `RetrieveWhatnotRoomInfo` | Live status, title, viewer count, categories and tags, with the seller's profile |

### Shopee LIVE API

Use `client.ShopeeLive` to browse the Shopee LIVE rooms that are on air in a marketplace, or look up a seller by username. Every call takes a region: `TH`, `SG`, `MY`, `ID`, `VN`, `PH`, `TW`, `BR`, `MX`, `CL` or `CO`.

```go
shopee, _, err := client.ShopeeLive.RetrieveShopeeFeed(ctx, eulerapi.SHOPEE_REGION_SG).Execute()
if err != nil {
	panic(err)
}
feed := shopee.GetResponse()
fmt.Println(len(feed.GetItems()))
```

| Method | What it returns |
|---|---|
| `RetrieveShopeeFeed` | Rooms that are live right now, with their seller and share links |
| `RetrieveShopeeRoomInfo` | A seller's room: live status, title, cover, viewer and item counts, stream URLs |
| `RetrieveShopeeUserId` | A seller's numeric ID and public profile |

### eBay LIVE API

Use `client.EBayLive` to find a seller's current eBay Live event by username, or read any event by its ID. Every call takes a region: `US`, `GB`, `CA`, `AU`, `FR`, `DE`, `IT` or `ES`.

```go
ebay, _, err := client.EBayLive.RetrieveEbayUserRoomInfo(ctx, eulerapi.EBAY_REGION_US, "SELLER_USERNAME").Execute()
if err != nil {
	panic(err)
}
room := ebay.GetRoomInfo()
fmt.Println(room.GetIsLive(), room.GetViewerCount())
```

| Method | What it returns |
|---|---|
| `RetrieveEbayUserRoomInfo` | The seller's current live event, with their profile |
| `RetrieveEbayUserId` | The event ID of the seller's current live event |
| `RetrieveEbayRoomInfo` | Any event by ID: live status, title, state, categories, viewer counts and playback URLs |

### TikTok API

Look up TikTok users, videos, comments, sounds and hashtags, search TikTok, run "Sign in with TikTok", and sign requests or solve captchas for your own automation.

| Field | What you can do |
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

| Field | What you can do |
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

### Your Euler Stream account

| Field | What you can do |
|---|---|
| `client.Accounts` / `client.Authentication` | Account details, rate limits, API keys and JWTs |
| `client.Spiral` | Your open Spiral connections and the rooms they are in. Spiral delivers LIVE events from every platform in real time |
| `client.TikTokWebSocketAPI` | Your TikTok LIVE cloud WebSocket connections and their state |
| `client.Analytics` | API usage analytics |

Per-endpoint Go examples for every operation are in the [Euler Stream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text).

## What you can build

- **TikTok LIVE overlays, alerts and chatbots** driven by real-time chat, gifts, likes and follows
- **TikTok LIVE games** controlled by chat commands or gifts
- **Multi-platform live monitoring**: "is this creator live?" checks and viewer counts across TikTok, Kick, Twitch and YouTube
- **Live shopping tools** that follow Shopee, eBay Live, Whatnot and TikTok LIVE sellers
- **Creator databases and dashboards** that combine profiles, follower counts and stream data from several platforms
- **TikTok data tools** built on users, videos, comments, search, sounds and hashtags

## Which module should I use?

| Module | What it has |
|---|---|
| **[`github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler`](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler)** | Everything: TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot |
| [`github.com/EulerStream/TikTok-Live-Api/sdk/go`](https://pkg.go.dev/github.com/EulerStream/TikTok-Live-Api/sdk/go) | TikTok LIVE only |

Both have the same package name, client and field names, so you can switch by changing the import path.

## Other languages

Euler Stream also has full SDKs for Node.js / TypeScript ([`@eulerstream/euler-api-sdk`](https://www.npmjs.com/package/@eulerstream/euler-api-sdk)), Python ([`EulerApiSdk`](https://pypi.org/project/EulerApiSdk/)), [C# / .NET](https://www.nuget.org/packages/EulerApiSdk) and [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk). Anything else can call the API over plain HTTP.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text)
- Documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_go&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
