package eulerstream_test

import (
	"reflect"
	"testing"

	eulerstream "github.com/EulerStream/Euler-Api-Sdk/sdk/go/euler"
)

// This module is the full SDK: every API group in the spec. No total is asserted,
// so the spec can add groups without touching this test.
var required = []string{
	"KickLive",
	"TwitchLive",
	"YouTubeLive",
	"ShopeeLive",
	"WhatnotLive",
	"EBayLive",
	"Spiral",
	"TikTok",
	"TikTokUsers",
	"TikTokVideos",
	"TikTokSearch",
	"TikTokOAuth",
	"TikTokSigning",
	"Captchas",
	"Analytics",
	"Webcast",
	"TikTokLiveAnchors",
	"TikTokLiveRooms",
	"TikTokLiveGifts",
	"Moderation",
	"TikTokWebSocketAPI",
	"Accounts",
	"Authentication",
}

func TestSurface(t *testing.T) {
	client := reflect.TypeOf(eulerstream.EulerStreamClient{})

	for _, name := range required {
		if _, ok := client.FieldByName(name); !ok {
			t.Errorf("expected the client to have %s", name)
		}
	}
}
