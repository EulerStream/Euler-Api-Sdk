# Changelog

## 1.0.0 (C# 2.0.0)

A major release of every package. It is generated from the public document of euler-api-server 1.4.4 (138 operations, up from 115).

| Package | Registry | Before | After |
|---------|----------|--------|-------|
| `@eulerstream/euler-api-sdk` | npm | 0.3.1 | 1.0.0 |
| `tiktok-api-sdk` | npm | 0.2.1 | 1.0.0 |
| `tiktok-live-api-sdk` | npm | 0.9.2 | 1.0.0 |
| `EulerApiSdk` | PyPI | 0.6.1 | 1.0.0 |
| `TikTokApiSdk` | PyPI | 0.2.0 | 1.0.0 |
| `TikTokLiveApiSdk` | PyPI | 0.1.1 | 1.0.0 |
| `EulerApiSdk` | NuGet | 1.6.0 | 2.0.0 |
| `com.eulerstream:euler-api-sdk` | Maven Central | 0.7.0 | 1.0.0 |
| `github.com/EulerStream/TikTok-Live-Api/sdk/go` | Go | v0.7.0 | v1.0.0 |
| `github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler` | Go | new | v1.0.0 |

### Added

- Kick, Twitch, YouTube, Shopee, eBay and Whatnot LIVE routes, and the Spiral connection routes, in the full SDKs.
- A full SDK for Go, `github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler`. `@eulerstream/euler-api-sdk` on npm and `EulerApiSdk` on PyPI are the full SDKs again.
- The connect routes and room info by room ID say why a LIVE is refused (`ConnectRefusalResponse`, on 403, 404 and 451).
- The user profile routes say why TikTok withholds an account (`TikTokAccountRestrictionDetail`).
- `ResolveTikTokShortLinkResponse.detail` says whether the URL was a short link and was resolved.
- `TikTokCatalogUser.country`, account scope 25, and the `live_restricted` room resolution reason.

### Breaking changes

Each one below lists what to change. Names are shown for TypeScript; the other languages follow their own casing (`allowed_channels` in Python, `AllowedChannels` in C# and Go, `getAllowedChannels()` in Java).

#### 1. `ApiKey.value` is gone; a listed key has `prefix` and `suffix`

API keys are stored hashed, so the full key exists only in the answer that creates it. `CreateKeyResponse.key` is now a `CreatedApiKey`, which has `value` as well as `prefix` and `suffix`. Every other answer carries `ApiKey`, without `value`. `prefix` is null for keys created before keys were hashed.

```ts
// Before
const { data } = await client.authentication.listKeys(accountId);
console.log(data.keys?.[0]?.value);

// After
const { data } = await client.authentication.listKeys(accountId);
const key = data.keys?.[0];
console.log(`${key?.prefix ?? ""}…${key?.suffix}`);

// The full key, once, at creation
const created = await client.authentication.createKey(accountId, { name: "ci" });
console.log(created.data.key?.value);
```

#### 2. `allowedCreators` is now `allowedChannels`, a map by platform

Applies to `JWTConfigurationWebSocketData` (what you send to create a JWT) and `SignedJWTConfigurationWebSocketData` (what comes back). The list of TikTok creators becomes a map from platform (`tiktok`, `twitch`, `kick`, `youtube`, `shopee`, `whatnot`, `ebay`) to a list of channels: null for any channel, `[]` for none. A platform the map leaves out is denied. Omitted, null or `{}` allows every channel on every platform.

```ts
// Before
websockets: { enabled: true, config: { maxWebSockets: 5, allowedCreators: ["tv_asahi_news"] } }

// After
websockets: { enabled: true, config: { maxWebSockets: 5, allowedChannels: { tiktok: ["tv_asahi_news"] } } }
```

#### 3. `SignedJWTConfiguration` has the same four blocks as the request

`CreateJWTResponse.config` was a flat object. It now has `metadata`, `api`, `websockets` and `cdn`, all required.

| Before | After |
|--------|-------|
| `config.id` | `config.metadata.id` |
| `config.expiresAt` | `config.metadata.expiresAt` |
| `config.ttl` | `config.metadata.expireAfter` |
| `config.accountId` | `config.metadata.accountId` |
| `config.apiKeyId` | `config.metadata.apiKeyId` |
| `config.name` | `config.metadata.name` |
| `config.extra` | `config.metadata.extra` |
| `config.limits` | `config.api.limits` (with `config.api.enabled`) |
| `config.webSocketData` | `config.websockets.config` (with `config.websockets.enabled`) |
| `config.cdn` (every field optional) | `config.cdn` (`enabled` required) |

```ts
// Before
const { data } = await client.authentication.createJWT(accountId, body);
console.log(data.config.id, data.config.expiresAt, data.config.webSocketData?.maxWebSockets);

// After
const { data } = await client.authentication.createJWT(accountId, body);
console.log(data.config.metadata.id, data.config.metadata.expiresAt, data.config.websockets.config?.maxWebSockets);
```

#### 4. `RetrieveAccountResponse` is now `RetrieveAccountSelfResponse`

`retrieveAccountSelf` (`GET /accounts/me`) answers `RetrieveAccountSelfResponse`. It has the same `code`, `message` and `account`, plus `credential`, which says whether the caller used an API key or a JWT. Only the type name changes for existing code.

```ts
// Before
import type { RetrieveAccountResponse } from "tiktok-live-api-sdk";

// After
import type { RetrieveAccountSelfResponse } from "tiktok-live-api-sdk";
```

#### 5. The TikTok Sounds, Tags and Links groups are one group, TikTok

The method names are unchanged; the group they hang from is not.

| Language | Before | After |
|----------|--------|-------|
| TypeScript | `client.tikTokSounds`, `client.tikTokTags`, `client.tikTokLinks` | `client.tikTok` |
| Python | `api.tik_tok_sounds`, `api.tik_tok_tags`, `api.tik_tok_links` | `api.tik_tok` |
| C# | `client.TikTokSounds`, `client.TikTokTags`, `client.TikTokLinks` | `client.TikTok` |
| Java | `client.tikTokSounds()`, `client.tikTokTags()`, `client.tikTokLinks()` | `client.tikTok()` |
| Go | `client.TikTokSounds`, `client.TikTokTags`, `client.TikTokLinks` | `client.TikTok` |

```ts
// Before
await client.tikTokSounds.retrieveTikTokSound(soundId);
await client.tikTokTags.retrieveTikTokTagVideos(tag);
await client.tikTokLinks.resolveTikTokShortLink(url);

// After
await client.tikTok.retrieveTikTokSound(soundId);
await client.tikTok.retrieveTikTokTagVideos(tag);
await client.tikTok.resolveTikTokShortLink(url);
```

```python
# Before
from TikTokApiSdk.api.tik_tok_sounds import retrieve_tik_tok_sound

# After
from TikTokApiSdk.api.tik_tok import retrieve_tik_tok_sound
```

The generated classes are renamed with them: `TikTokSoundsApi`, `TikTokTagsApi` and `TikTokLinksApi` are now `TikTokApi`.

#### 6. `tiktok-api-sdk` and `TikTokApiSdk` no longer have the TikTok LIVE routes

These two packages are TikTok without LIVE. The groups below are gone from them and are in the LIVE package and in the full SDK.

| Language | Groups removed |
|----------|----------------|
| TypeScript (`tiktok-api-sdk`) | `webcast`, `rooms`, `anchors`, `gifts`, `rankings`, `agencies`, `alerts`, `alertTargets`, `moderation`, `tikTokLiveEvents`, `tikTokWebSocketAPI` |
| Python (`TikTokApiSdk`) | `tik_tok_live`, `tik_tok_live_rooms`, `tik_tok_live_anchors`, `tik_tok_live_gifts`, `tik_tok_live_rankings`, `tik_tok_live_agencies`, `tik_tok_live_alerts`, `tik_tok_live_alert_targets`, `tik_tok_live_moderation`, `tik_tok_live_events`, `tik_tok_web_socket_api` |

```bash
# Before
npm install tiktok-api-sdk

# After, if you call any LIVE route
npm install @eulerstream/euler-api-sdk   # everything
npm install tiktok-live-api-sdk          # TikTok LIVE only
```

```python
# Before
from TikTokApiSdk.api.tik_tok_live_rooms import retrieve_room_info_by_room_id

# After
from EulerApiSdk.api.tik_tok_live_rooms import retrieve_room_info_by_room_id
```

#### 7. The Go module `github.com/EulerStream/TikTok-Live-Api/sdk/go` is TikTok LIVE only

`Analytics`, `Captchas`, `TikTokOAuth`, `TikTokSearch`, `TikTokSigning`, `TikTokUsers`, `TikTokVideos`, `TikTokSounds`, `TikTokTags` and `TikTokLinks` are gone from its client. They are in the new full module.

```go
// Before
import eulerstream "github.com/EulerStream/TikTok-Live-Api/sdk/go"

// After, if you call anything outside TikTok LIVE
import eulerstream "github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler"
```

Both modules are v1, so neither import path gains a `/v2` suffix.

#### 8. `GiftGalleryProgressItem.sponsor_id` is a string

The sponsor's TikTok user ID is a 64-bit number, which a JSON number cannot hold exactly. It is `"0"` when the gift has no sponsor.

```ts
// Before
if (item.sponsor_id !== 0) { /* … */ }

// After
if (item.sponsor_id !== "0") { /* … */ }
```

#### 9. `@eulerstream/euler-api-sdk` and `EulerApiSdk` (PyPI) are the full SDK again

Both were retired in favour of the TikTok packages; their last releases (0.3.1 on npm, 0.6.1 on PyPI) are old or inert. 1.0.0 is the complete, current SDK, so treat an upgrade from those releases as a new install and follow the package's README.

### Not breaking

- Every TikTok LIVE route moved from `/webcast/...` to `/tiktok/live/...`. The SDK methods keep their names and parameters, and the API still answers at `/webcast/...`, so earlier SDK releases keep working.
- `tiktok-live-api-sdk` and `TikTokLiveApiSdk` keep the groups they had.
