import assert from "node:assert";
import * as fs from "node:fs";
import { fileURLToPath } from "node:url";

// tiktok-live-api-sdk ships the TikTok LIVE groups plus the account groups a
// LIVE integration needs. The rest of TikTok is in tiktok-api-sdk, and
// @eulerstream/euler-api-sdk has everything. The split is decided by
// spec/packages.json; these lists pin the outcome so a change to the rules that
// moves a group in or out fails here.
const REQUIRED = [
    "TikTokLIVEApi",
    "TikTokLIVEGiftsApi",
    "TikTokLIVEModerationApi",
    "TikTokWebSocketAPIApi",
    "AccountsApi",
    "AuthenticationApi",
];

// The OAuth group is TikTokGeneralApi or TikTokOAuthApi, whichever tag the
// committed spec carries; neither belongs here.
const NOT_HERE = [
    "AnalyticsApi",
    "TikTokApi",
    "TikTokGeneralApi",
    "TikTokOAuthApi",
    "TikTokSigningApi",
    "TikTokCaptchasApi",
    "TikTokUsersApi",
    "TikTokVideosApi",
    "KickLIVEApi",
    "TwitchLIVEApi",
    "SpiralApi",
];

const manifestPath = fileURLToPath(new URL("./sdk-manifest.json", import.meta.url));
const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf-8"));
const classNames: string[] = manifest.apis.map((api: { className: string }) => api.className);

for (const name of REQUIRED) {
    assert.ok(classNames.includes(name), `tiktok-live-api-sdk should expose ${name}`);
}

for (const name of NOT_HERE) {
    assert.ok(!classNames.includes(name), `tiktok-live-api-sdk must not expose ${name}`);
}

// No total is asserted. A new "TikTok LIVE ..." tag joins this package
// automatically (spec/packages.json), and a fixed count would fail the build,
// and with it every release, the day the server adds one.

console.log(`surface OK: ${classNames.length} API groups`);
