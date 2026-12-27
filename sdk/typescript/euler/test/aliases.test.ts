import assert from "node:assert";
// Imported from the build output on purpose: this checks the names and types
// that package consumers actually receive. Run `pnpm run build` first.
import Default, { EulerApiSdk, EulerStreamApiClient } from "../dist/index.js";

assert.strictEqual(Default, EulerApiSdk, "default export should be EulerApiSdk");
assert.strictEqual(
    EulerStreamApiClient,
    EulerApiSdk,
    "deprecated EulerStreamApiClient should be the same class",
);
assert.strictEqual(EulerApiSdk.name, "EulerApiSdk");

// The deprecated name must keep working as a type as well as a value; tsc
// checks this file against dist/index.d.ts (see tsconfig.test.json).
const legacy: EulerStreamApiClient = new EulerStreamApiClient();
const current: EulerApiSdk = legacy;
assert.ok(current.tikTokUsers, "client should expose the tikTokUsers API group");
assert.ok(current.webcast, "client should expose the webcast API group");
assert.ok(current.kickLive, "client should expose the kickLive API group");

console.log("aliases OK");
