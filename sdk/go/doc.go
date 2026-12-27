// Package eulerstream is the TikTok LIVE API SDK for Go, the official Go client
// for the [EulerStream] TikTok LIVE API.
//
// Connect to any TikTok LIVE stream by @username and receive real-time chat
// messages, gifts, likes, follows, shares, viewer counts, room stats and PK
// battles over a managed WebSocket, plus a fully typed client for LIVE rooms,
// creators, gifts, rankings, LIVE alerts, moderation and agencies. EulerStream
// hosts and maintains the connection layer, so your integration keeps working
// when TikTok changes its webcast protocol.
//
// This module covers TikTok LIVE only. For the full SDK, with TikTok users,
// videos, search and signing as well as Kick, Twitch, YouTube, Shopee, eBay and
// Whatnot, use github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler.
//
// Get a free API key at https://www.eulerstream.com/register, then:
//
//	client := eulerstream.NewEulerStreamClient(eulerstream.WithAPIKey("YOUR_API_KEY"))
//
//	// List the hashtags TikTok LIVE streams are grouped under
//	hashtags, _, err := client.Webcast.RetrieveHashtagList(ctx).Execute()
//
//	// Business plan: get the TikTok LIVE WebSocket URL from the creator's @username
//	webcast, _, err := client.TikTokLiveAnchors.FetchWebcastURLByUniqueId(ctx, "tv_asahi_news").Execute()
//
// Every API group is a field on [EulerStreamClient]; see the [EulerStream docs]
// for per-endpoint Go examples, and [pricing] for the free Community tier and
// paid plans.
//
// This project is not affiliated with, endorsed by, or connected to TikTok or
// ByteDance.
//
// [EulerStream]: https://www.eulerstream.com
// [EulerStream docs]: https://www.eulerstream.com/docs/intro
// [pricing]: https://www.eulerstream.com/pricing
package eulerstream
