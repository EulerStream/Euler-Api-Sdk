package eulerstream

import (
	"net/http"

	eulerapi "github.com/EulerStream/TikTok-Live-Api/sdk/go/generated"
)

// EulerStreamClient is a convenience wrapper around the generated API client.
// It exposes each API service group as a named field with a friendly name.
type EulerStreamClient struct {
	Accounts *eulerapi.AccountsAPIService
	Authentication *eulerapi.AuthenticationAPIService
	Webcast *eulerapi.TikTokLIVEAPIService
	TikTokLiveAgencies *eulerapi.TikTokLIVEAgenciesAPIService
	AlertTargets *eulerapi.TikTokLIVEAlertTargetsAPIService
	Alerts *eulerapi.TikTokLIVEAlertsAPIService
	TikTokLiveAnchors *eulerapi.TikTokLIVEAnchorsAPIService
	TikTokLiveEvents *eulerapi.TikTokLIVEEventsAPIService
	TikTokLiveGifts *eulerapi.TikTokLIVEGiftsAPIService
	Moderation *eulerapi.TikTokLIVEModerationAPIService
	TikTokLiveRankings *eulerapi.TikTokLIVERankingsAPIService
	TikTokLiveRooms *eulerapi.TikTokLIVERoomsAPIService
	TikTokWebSocketAPI *eulerapi.TikTokWebSocketAPIAPIService

	// Raw gives direct access to the underlying generated APIClient.
	Raw *eulerapi.APIClient
}

// ClientOption configures the EulerStreamClient.
type ClientOption func(*eulerapi.Configuration)

// WithAPIKey sets the default API key header for all requests.
func WithAPIKey(apiKey string) ClientOption {
	return func(cfg *eulerapi.Configuration) {
		cfg.AddDefaultHeader("apiKey", apiKey)
	}
}

// WithHTTPClient sets a custom http.Client for all requests.
func WithHTTPClient(client *http.Client) ClientOption {
	return func(cfg *eulerapi.Configuration) {
		cfg.HTTPClient = client
	}
}

// WithServerURL sends all requests to the given base URL.
func WithServerURL(url string) ClientOption {
	return func(cfg *eulerapi.Configuration) {
		cfg.Servers = eulerapi.ServerConfigurations{{URL: url}}
	}
}

// WithServerIndex selects which server to use (0=Public, 1=Enterprise, 2=Staging).
// An index with no server is ignored.
func WithServerIndex(index int) ClientOption {
	return func(cfg *eulerapi.Configuration) {
		if index >= 0 && index < len(cfg.Servers) {
			cfg.Servers = eulerapi.ServerConfigurations{cfg.Servers[index]}
		}
	}
}

// NewEulerStreamClient creates a new client with the given options.
func NewEulerStreamClient(opts ...ClientOption) *EulerStreamClient {
	cfg := eulerapi.NewConfiguration()

	for _, opt := range opts {
		opt(cfg)
	}

	raw := eulerapi.NewAPIClient(cfg)

	return &EulerStreamClient{
		Accounts: raw.AccountsAPI,
		Authentication: raw.AuthenticationAPI,
		Webcast: raw.TikTokLIVEAPI,
		TikTokLiveAgencies: raw.TikTokLIVEAgenciesAPI,
		AlertTargets: raw.TikTokLIVEAlertTargetsAPI,
		Alerts: raw.TikTokLIVEAlertsAPI,
		TikTokLiveAnchors: raw.TikTokLIVEAnchorsAPI,
		TikTokLiveEvents: raw.TikTokLIVEEventsAPI,
		TikTokLiveGifts: raw.TikTokLIVEGiftsAPI,
		Moderation: raw.TikTokLIVEModerationAPI,
		TikTokLiveRankings: raw.TikTokLIVERankingsAPI,
		TikTokLiveRooms: raw.TikTokLIVERoomsAPI,
		TikTokWebSocketAPI: raw.TikTokWebSocketAPIAPI,
		Raw: raw,
	}
}
