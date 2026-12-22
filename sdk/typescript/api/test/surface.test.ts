import assert from "node:assert";
import * as fs from "node:fs";
import { fileURLToPath } from "node:url";

// tiktok-api-sdk ships TikTok without TikTok LIVE, plus the account groups. The
// LIVE groups are in tiktok-live-api-sdk, and @eulerstream/euler-api-sdk has
// everything. The split is decided by spec/packages.json; these lists pin the
// outcome so a change to the rules that moves a group in or out fails here.
const REQUIRED: Record<string, string> = {
    AccountsApi: "accounts",
    AuthenticationApi: "authentication",
    AnalyticsApi: "analytics",
    TikTokApi: "tikTok",
    TikTokUsersApi: "tikTokUsers",
    TikTokVideosApi: "tikTokVideos",
    TikTokSearchApi: "tikTokSearch",
    TikTokOAuthApi: "tikTokOAuth",
    TikTokSigningApi: "signing",
    TikTokCaptchasApi: "captchas",
};

const manifestPath = fileURLToPath(new URL("./sdk-manifest.json", import.meta.url));
const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf-8"));
const groups = new Map<string, string>(
    manifest.apis.map((api: { className: string; propName: string }) => [api.className, api.propName]),
);

for (const [className, propName] of Object.entries(REQUIRED)) {
    assert.strictEqual(groups.get(className), propName, `${className} should be client.${propName}`);
}

// Covers the TikTok LIVE groups and every other platform's, which are all
// tagged "<Platform> LIVE" in the spec.
for (const className of groups.keys()) {
    assert.ok(!className.includes("LIVE"), `tiktok-api-sdk must not expose ${className}`);
}

for (const className of ["TikTokWebSocketAPIApi", "SpiralApi"]) {
    assert.ok(!groups.has(className), `tiktok-api-sdk must not expose ${className}`);
}

// No total is asserted. A new "TikTok ..." tag joins this package automatically
// (spec/packages.json), and a fixed count would fail the build, and with it
// every release, the day the server adds one.

console.log(`surface OK: ${groups.size} API groups`);
