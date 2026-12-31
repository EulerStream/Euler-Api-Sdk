# TikTok API SDK for Node.js & TypeScript

[![npm version](https://img.shields.io/npm/v/tiktok-api-sdk?color=0274b5)](https://www.npmjs.com/package/tiktok-api-sdk)
[![npm downloads](https://img.shields.io/npm/dm/tiktok-api-sdk)](https://www.npmjs.com/package/tiktok-api-sdk)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE)
[![Discord](https://img.shields.io/badge/Discord-join-5865F2)](https://www.eulerstream.com/discord)

`tiktok-api-sdk` is the official Node.js / TypeScript client for the [EulerStream TikTok API](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text). Use one typed TikTok API client to **look up TikTok users, videos, comments, sounds and hashtags**, **search TikTok**, run **TikTok OAuth**, **sign TikTok web requests** and **solve TikTok captchas**.

The TikTok API behind this SDK is hosted by EulerStream, the managed TikTok backend behind [TikTokLive](https://github.com/isaackogan/TikTokLive) (Python) and [TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector) (Node.js). Request signing and captcha solving are maintained for you, so your integration keeps working when TikTok changes.

> Unofficial: this project is not affiliated with, endorsed by, or connected to TikTok or ByteDance.

**Looking for the full SDK?** This package covers TikTok without TikTok LIVE. [`@eulerstream/euler-api-sdk`](https://www.npmjs.com/package/@eulerstream/euler-api-sdk) is the full, unsplit SDK: everything here, plus TikTok LIVE, Kick, Twitch, YouTube, Shopee, eBay and Whatnot. Only need TikTok LIVE? Install [`tiktok-live-api-sdk`](https://www.npmjs.com/package/tiktok-live-api-sdk).

## Installation

```bash
npm install tiktok-api-sdk
# or
pnpm add tiktok-api-sdk
# or
yarn add tiktok-api-sdk
```

Requires Node.js 18+. Ships ESM with bundled TypeScript declarations.

## TikTok API quick start

1. [Create a free EulerStream account](https://www.eulerstream.com/register?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text) (no credit card required)
2. Copy your API key from the dashboard
3. Make your first TikTok API calls:

```ts
import TikTokApiSdk from "tiktok-api-sdk";

const client = new TikTokApiSdk({ apiKey: "YOUR_API_KEY" });

// TikTok users API: look up any TikTok user by @username
const user = await client.tikTokUsers.retrieveTikTokUserBasic("tv_asahi_news");
console.log(user.data.user?.nickname);

// TikTok videos API: a creator's latest videos, newest first
const videos = await client.tikTokUsers.retrieveTikTokUserVideos("tv_asahi_news");
console.log(videos.data.videos?.length);

// TikTok short links: resolve a share link to the full TikTok URL
const link = await client.tikTok.resolveTikTokShortLink("https://vm.tiktok.com/YOUR_LINK/");
console.log(link.data.url);
```

Every method returns an Axios response (`res.status`, `res.data`, `res.headers`). The client defaults to `https://api.eulerstream.com`; pass `basePath` to override it.

## What the TikTok API covers

The client exposes one typed property per API group. Each is generated from the [EulerStream OpenAPI spec](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text), so it always matches the live TikTok API.

| TikTok API | Property | Methods |
|---|---|---|
| **TikTok users API** | `client.tikTokUsers` | `retrieveTikTokUserBasic`, `retrieveTikTokUserProfile`, `retrieveTikTokUserRegion`, `retrieveTikTokUserVideos`, `retrieveTikTokUserReposts`, `retrieveTikTokUserStories`, `retrieveTikTokUserPlaylists`, `retrieveTikTokPlaylistVideos`, `retrieveTikTokUserInfo`, plus the users catalog (`searchTikTokUsersCatalog`, `retrieveTikTokUsersCatalogUsername`, `retrieveTikTokUsersCatalogNumericId`) |
| **TikTok videos API** | `client.tikTokVideos` | `retrieveTikTokVideoDetailed`, `retrieveTikTokVideoComments`, `retrieveTikTokVideoCommentReplies`, `retrieveTikTokVideoCaptions`, `retrieveTikTokVideoThumbnail` |
| **TikTok search API** | `client.tikTokSearch` | `searchTikTokGeneral`, `searchTikTokVideos`, `searchTikTokUsers`, `searchTikTokPhotos`, `searchTikTokAutocomplete` |
| **TikTok sounds API** | `client.tikTok` | `retrieveTikTokSound`, `retrieveTikTokSoundVideos` |
| **TikTok hashtags API** | `client.tikTok` | `retrieveTikTokTagVideos` |
| **TikTok short links** | `client.tikTok` | `resolveTikTokShortLink`, `resolveTikTokShortLinkMetadata` |
| **TikTok OAuth** | `client.tikTokOAuth` | `exchangeToken`, `introspectToken`, `revokeToken`, `validateRefreshToken`, `getUserInfo`, `getPublicClient` |
| **TikTok request signing** | `client.signing` | `signTikTokUrl`, plus decryptors for TikTok's encrypted payloads |
| **TikTok captcha solving** | `client.captchas` | `completePuzzleCaptcha`, `completeShapesCaptcha`, `completeIconCaptcha`, `completeWhirlCaptcha` |
| **Your account** | `client.accounts` / `client.authentication` / `client.analytics` | Account details, rate limits, API keys, JWTs and usage analytics |

Per-endpoint TypeScript examples for every TikTok API operation are in the [EulerStream API docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text).

## TikTok LIVE and other platforms

| Package | What it has |
|---|---|
| **`tiktok-api-sdk`** | TikTok only, without TikTok LIVE |
| [`tiktok-live-api-sdk`](https://www.npmjs.com/package/tiktok-live-api-sdk) | TikTok LIVE only: rooms, creators, gifts, rankings, alerts and moderation |
| [`@eulerstream/euler-api-sdk`](https://www.npmjs.com/package/@eulerstream/euler-api-sdk) | The full SDK: both of the above, plus Kick, Twitch, YouTube, Shopee, eBay and Whatnot |

All three work the same way and use the same property and method names, so you can switch by changing the package name and the imported class.

## What you can build with the TikTok API

- **Creator lookups and profile tools** backed by TikTok user profiles, a creator's videos, reposts, stories and playlists, and the users catalog
- **Video tools** that fetch TikTok video details, comments, replies, captions and thumbnails by ID
- **Search and discovery** across TikTok videos, users and photos, plus the videos under a hashtag or a sound
- **"Sign in with TikTok" flows** using the OAuth token, introspection and revocation routes
- **Scrapers and data pipelines** that sign TikTok web requests through the API instead of maintaining signature code
- **Captcha handling** for your own TikTok automation: puzzle, shapes, icon and whirl solvers

## Other languages

The TikTok API SDK is also available for [Python](https://pypi.org/project/TikTokApiSdk/), [C# / .NET](https://www.nuget.org/packages/EulerApiSdk), [Java](https://central.sonatype.com/artifact/com.eulerstream/euler-api-sdk) and [Go](https://pkg.go.dev/github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler), and anything else can call the TikTok API over plain HTTP.

## Links

- Website: [eulerstream.com](https://www.eulerstream.com?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text)
- TikTok API documentation: [eulerstream.com/docs](https://www.eulerstream.com/docs/intro?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text)
- OpenAPI reference: [eulerstream.com/docs/api](https://www.eulerstream.com/docs/api?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text)
- Pricing (free tier available): [eulerstream.com/pricing](https://www.eulerstream.com/pricing?utm_source=eulerstream_euler_api_sdk_typescript_api&utm_medium=referral&utm_campaign=readme_text)
- Community: [Discord](https://www.eulerstream.com/discord)
- Source and issues: [github.com/EulerStream/Euler-Api-Sdk](https://github.com/EulerStream/Euler-Api-Sdk)

## License

[MIT](https://github.com/EulerStream/Euler-Api-Sdk/blob/master/LICENSE) © EulerStream
