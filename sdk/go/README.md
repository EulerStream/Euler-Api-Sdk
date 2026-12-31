# TikTok LIVE API SDK for Go

[![Go Reference](https://pkg.go.dev/badge/github.com/EulerStream/TikTok-Live-Api/sdk/go.svg)](https://pkg.go.dev/github.com/EulerStream/TikTok-Live-Api/sdk/go)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`github.com/EulerStream/TikTok-Live-Api/sdk/go` is the official Go client for the [EulerStream TikTok LIVE API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text). Connect to any TikTok LIVE stream by `@username` and receive real-time **chat messages, gifts, likes, follows, shares, viewer counts, room stats and PK battles** over a managed WebSocket, plus a fully typed client for LIVE rooms, creators, gifts, rankings, LIVE alerts, moderation and agencies.

EulerStream is the managed TikTok LIVE backend behind [gotiktoklive](https://github.com/steampoweredtaco/gotiktoklive), [TikTokLive](https://github.com/isaackogan/TikTokLive) (Python) and [TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector) (Node.js). The connection layer is hosted and maintained for you, so your integration keeps working when TikTok changes its webcast protocol.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok or ByteDance.

This module covers TikTok LIVE only. For everything in one client, including TikTok users, videos, search and signing as well as Kick, Twitch, YouTube, Shopee, eBay and Whatnot, use the full SDK, [`github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler`](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler).

## Installation

```bash
go get github.com/EulerStream/TikTok-Live-Api/sdk/go
```

Requires Go 1.18+. The module has no dependencies outside the standard library.

## Quick start

1. [Create a free EulerStream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first calls:

```go
package main

import (
	"context"
	"fmt"

	eulerstream "github.com/EulerStream/TikTok-Live-Api/sdk/go"
)

func main() {
	ctx := context.Background()
	client := eulerstream.NewEulerStreamClient(eulerstream.WithAPIKey("YOUR_API_KEY"))

	// List the hashtags TikTok LIVE streams are grouped under
	hashtags, _, err := client.Webcast.RetrieveHashtagList(ctx).Execute()
	if err != nil {
		panic(err)
	}
	fmt.Println(hashtags.GetMessage())

	// Business plan: fetch the TikTok LIVE WebSocket URL straight from the creator's @username
	_, webcast, err := client.TikTokLiveAnchors.FetchWebcastURLByUniqueId(ctx, "tv_asahi_news").Execute()
	fmt.Println(webcast.Status, err)
}
```

Every call returns `(result, *http.Response, error)`. Use `eulerstream.WithHTTPClient` to supply your own `*http.Client` (timeouts, proxies, transports), `eulerstream.WithServerURL` to send requests to another server, and `client.Raw` for the underlying generated `APIClient`.

## What you can build

- **Live stream overlays** for OBS and browser sources showing TikTok LIVE chat, gifts and top gifters
- **Gift and follow alerts** that trigger sounds, animations or webhooks in real time
- **TikTok LIVE games** controlled by chat commands or gifts
- **Chatbots and moderation tools** that respond to and moderate TikTok LIVE chat
- **Analytics dashboards** tracking diamonds, viewer retention and top supporters
- **LIVE monitoring**: bulk "is this creator live?" checks and LIVE start/end alerts for thousands of accounts

## API coverage

The client exposes one typed field per API group. Each is generated from the [EulerStream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text), so it always matches the live API.

| Field | TikTok LIVE API group |
|---|---|
| `client.Webcast` | Core TikTok LIVE: bulk live checks, webcast feed, hashtag lists, rankings |
| `client.TikTokLiveAnchors` | Creators: webcast URL by `@username`, room info / ID / cover, gift gallery, earnings, moderators, LIVE analytics |
| `client.TikTokLiveRooms` | LIVE rooms: webcast URL by room ID, room info, room gifts, send chat |
| `client.TikTokLiveEvents` | LIVE events a creator has scheduled |
| `client.TikTokLiveGifts` | TikTok LIVE gift catalog: list, search and look up gifts |
| `client.TikTokLiveRankings` | Creator leaderboards, rankings and ranking history |
| `client.TikTokLiveAgencies` | TikTok LIVE agency catalog |
| `client.Alerts` / `client.AlertTargets` | TikTok LIVE start/end alerts and webhook targets |
| `client.Moderation` | Kicks, bans, mutes, sensitive words and comment toggles |
| `client.TikTokWebSocketAPI` | Your cloud WebSocket connections and their state |
| `client.Accounts` / `client.Authentication` | Your EulerStream account, rate limits, API keys and JWTs |

Per-endpoint Go examples for every operation are in the [EulerStream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text).

## Which module should I use?

| Module | What it has |
|---|---|
| [`github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler`](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler) | Everything: TikTok, TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot |
| **[`github.com/EulerStream/TikTok-Live-Api/sdk/go`](https://pkg.go.dev/github.com/EulerStream/TikTok-Live-Api/sdk/go)** | TikTok LIVE only |

Both have the same package name, client and field names, so you can switch by changing the import path.

## Other languages

The TikTok LIVE API SDK is also available for [Node.js / TypeScript](https://www.npmjs.com/package/tiktok-live-api-sdk) and [Python](https://pypi.org/project/TikTokLiveApiSdk/), and is part of the full SDKs for [C# / .NET](https://www.nuget.org/packages/EulerApiSdk) and [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk). Anything else can use the language-agnostic WebSocket directly.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text)
- Documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_go_live&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
