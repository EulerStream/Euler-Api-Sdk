import assert from "node:assert";
import * as fs from "node:fs";
import { fileURLToPath } from "node:url";

// @eulerstream/euler-api-sdk is the full SDK: every API group in the spec. That
// makes it a superset of tiktok-api-sdk and tiktok-live-api-sdk, plus the
// platforms that are only here. No total is asserted, so the spec can add
// groups without touching this test.
const ONLY_HERE: Record<string, string> = {
    KickLIVEApi: "kickLive",
    TwitchLIVEApi: "twitchLive",
    YouTubeLIVEApi: "youTubeLive",
    ShopeeLIVEApi: "shopeeLive",
    WhatnotLIVEApi: "whatnotLive",
    EBayLIVEApi: "eBayLive",
    SpiralApi: "spiral",
};

interface ApiEntry {
    className: string;
    propName: string;
}

function manifestOf(relativePath: string): ApiEntry[] {
    const manifestPath = fileURLToPath(new URL(relativePath, import.meta.url));
    return JSON.parse(fs.readFileSync(manifestPath, "utf-8")).apis;
}

const groups = new Map(manifestOf("./sdk-manifest.json").map((api) => [api.className, api.propName]));

for (const [className, propName] of Object.entries(ONLY_HERE)) {
    assert.strictEqual(groups.get(className), propName, `${className} should be client.${propName}`);
}

// Same property names too, so switching to this package is an import change.
// The manifests are committed, so this runs without generating the others.
for (const other of ["api", "live"]) {
    for (const { className, propName } of manifestOf(`../../${other}/test/sdk-manifest.json`)) {
        assert.strictEqual(
            groups.get(className),
            propName,
            `sdk/typescript/${other} has ${className} as client.${propName}, so the full SDK should too`,
        );
    }
}

console.log(`surface OK: ${groups.size} API groups`);
