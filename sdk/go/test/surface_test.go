package eulerstream_test

import (
	"reflect"
	"testing"

	eulerstream "github.com/EulerStream/TikTok-Live-Api/sdk/go"
)

// This module ships the TikTok LIVE groups plus the account groups a LIVE
// integration needs. Everything else is in the full SDK, sdk/go/euler. The split
// is decided by spec/packages.json; these lists pin the outcome. No total is
// asserted, so a new "TikTok LIVE ..." tag can join without touching this test.
var required = []string{
	"Webcast",
	"TikTokLiveAnchors",
	"TikTokLiveRooms",
	"TikTokLiveGifts",
	"Moderation",
	"TikTokWebSocketAPI",
	"Accounts",
	"Authentication",
}

var notHere = []string{
	"Analytics",
	"TikTok",
	"TikTokOAuth",
	"TikTokSigning",
	"TikTokUsers",
	"TikTokVideos",
	"Captchas",
	"KickLive",
	"TwitchLive",
	"Spiral",
}

func TestSurface(t *testing.T) {
	client := reflect.TypeOf(eulerstream.EulerStreamClient{})

	for _, name := range required {
		if _, ok := client.FieldByName(name); !ok {
			t.Errorf("expected the client to have %s", name)
		}
	}

	for _, name := range notHere {
		if _, ok := client.FieldByName(name); ok {
			t.Errorf("expected the client not to have %s", name)
		}
	}
}
