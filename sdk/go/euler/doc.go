// Package eulerstream is the Euler Stream API SDK for Go, the official Go client
// for the whole [Euler Stream] API.
//
// One API key and one typed client cover TikTok, TikTok LIVE, Kick, Twitch,
// YouTube, Shopee, eBay and Whatnot: check who is live, read room info and viewer
// counts, look up creators and sellers, search TikTok, and manage LIVE alerts and
// moderation.
//
// Get a free API key at https://www.eulerstream.com/register, then:
//
//	client := eulerstream.NewEulerStreamClient(eulerstream.WithAPIKey("YOUR_API_KEY"))
//
//	// TikTok: look up any user by @username
//	user, _, err := client.TikTokUsers.RetrieveTikTokUserBasic(ctx, "tv_asahi_news").Execute()
//
//	// Kick: a channel's public profile
//	channel, _, err := client.KickLive.RetrieveKickUserProfile(ctx, "xqc").Execute()
//
// Room info works the same way on every platform and needs a paid plan:
//
//	// Twitch, YouTube Live, Whatnot
//	room, _, err := client.TwitchLive.RetrieveTwitchRoomInfo(ctx, "twitch").Execute()
//	room, _, err := client.YouTubeLive.RetrieveYouTubeRoomInfo(ctx, "@LofiGirl").Execute()
//	room, _, err := client.WhatnotLive.RetrieveWhatnotRoomInfo(ctx, "SELLER").Execute()
//
//	// Shopee Live and eBay Live take a marketplace region
//	feed, _, err := client.ShopeeLive.RetrieveShopeeFeed(ctx, eulerapi.SHOPEE_REGION_SG).Execute()
//	event, _, err := client.EBayLive.RetrieveEbayUserRoomInfo(ctx, eulerapi.EBAY_REGION_US, "SELLER").Execute()
//
// Every API group in the [Euler Stream OpenAPI spec] is a field on
// [EulerStreamClient]; see the [Euler Stream docs] for per-endpoint Go examples,
// and [pricing] for the free Community tier and paid plans.
//
// This project is not affiliated with, endorsed by, or connected to TikTok,
// ByteDance, Kick, Twitch, YouTube, Shopee, eBay or Whatnot.
//
// [Euler Stream]: https://www.eulerstream.com
// [Euler Stream OpenAPI spec]: https://www.eulerstream.com/docs/openapi
// [Euler Stream docs]: https://www.eulerstream.com/docs/intro
// [pricing]: https://www.eulerstream.com/pricing
package eulerstream
