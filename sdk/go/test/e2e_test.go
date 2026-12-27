package eulerstream_test

import (
	"context"
	"net/http"
	"testing"

	eulerstream "github.com/EulerStream/TikTok-Live-Api/sdk/go"
)

func TestGetRateLimits_E2E(t *testing.T) {
	client := eulerstream.NewEulerStreamClient()

	// CI has no secrets, so this must be a route that answers without an API key
	// and is not itself rate limited.
	limits, httpResp, err := client.Accounts.GetRateLimits(context.Background()).Execute()
	if err != nil {
		t.Fatalf("GetRateLimits returned error: %v", err)
	}

	if httpResp.StatusCode != http.StatusOK {
		t.Fatalf("expected status 200, got %d", httpResp.StatusCode)
	}

	if limits == nil {
		t.Fatal("expected non-nil rate limits, got nil")
	}
}
