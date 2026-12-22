package com.eulerstream;

import com.eulerstream.api.AccountsApi;
import com.eulerstream.api.AnalyticsApi;
import com.eulerstream.api.AuthenticationApi;
import com.eulerstream.api.EBayLiveApi;
import com.eulerstream.api.KickLiveApi;
import com.eulerstream.api.ShopeeLiveApi;
import com.eulerstream.api.SpiralApi;
import com.eulerstream.api.TikTokApi;
import com.eulerstream.api.TikTokCaptchasApi;
import com.eulerstream.api.TikTokLiveAgenciesApi;
import com.eulerstream.api.TikTokLiveAlertTargetsApi;
import com.eulerstream.api.TikTokLiveAlertsApi;
import com.eulerstream.api.TikTokLiveAnchorsApi;
import com.eulerstream.api.TikTokLiveApi;
import com.eulerstream.api.TikTokLiveEventsApi;
import com.eulerstream.api.TikTokLiveGiftsApi;
import com.eulerstream.api.TikTokLiveModerationApi;
import com.eulerstream.api.TikTokLiveRankingsApi;
import com.eulerstream.api.TikTokLiveRoomsApi;
import com.eulerstream.api.TikTokOAuthApi;
import com.eulerstream.api.TikTokSearchApi;
import com.eulerstream.api.TikTokSigningApi;
import com.eulerstream.api.TikTokUsersApi;
import com.eulerstream.api.TikTokVideosApi;
import com.eulerstream.api.TikTokWebSocketApiApi;
import com.eulerstream.api.TwitchLiveApi;
import com.eulerstream.api.WhatnotLiveApi;
import com.eulerstream.api.YouTubeLiveApi;

/**
 * EulerStream API Client
 *
 * <p>A convenience wrapper that aggregates all generated API classes into a single client.
 * Supports a builder pattern for idiomatic Java configuration.</p>
 *
 * <pre>{@code
 * EulerStreamApiClient client = EulerStreamApiClient.builder()
 *     .apiKey("your-api-key")
 *     .build();
 *
 * // Use the client
 * client.tikTokUsers().retrieveTikTokUserBasic("tv_asahi_news", null);
 * client.kickLive().retrieveKickRoomInfo("xqc");
 * }</pre>
 */
public class EulerStreamApiClient {

    private final ApiClient apiClient;

    private final AccountsApi accounts;
    private final AnalyticsApi analytics;
    private final AuthenticationApi authentication;
    private final EBayLiveApi eBayLive;
    private final KickLiveApi kickLive;
    private final ShopeeLiveApi shopeeLive;
    private final SpiralApi spiral;
    private final TikTokApi tikTok;
    private final TikTokCaptchasApi captchas;
    private final TikTokLiveAgenciesApi tikTokLiveAgencies;
    private final TikTokLiveAlertTargetsApi alertTargets;
    private final TikTokLiveAlertsApi alerts;
    private final TikTokLiveAnchorsApi tikTokLiveAnchors;
    private final TikTokLiveApi webcast;
    private final TikTokLiveEventsApi tikTokLiveEvents;
    private final TikTokLiveGiftsApi tikTokLiveGifts;
    private final TikTokLiveModerationApi moderation;
    private final TikTokLiveRankingsApi tikTokLiveRankings;
    private final TikTokLiveRoomsApi tikTokLiveRooms;
    private final TikTokOAuthApi tikTokOAuth;
    private final TikTokSearchApi tikTokSearch;
    private final TikTokSigningApi tikTokSigning;
    private final TikTokUsersApi tikTokUsers;
    private final TikTokVideosApi tikTokVideos;
    private final TikTokWebSocketApiApi tikTokWebSocketApi;
    private final TwitchLiveApi twitchLive;
    private final WhatnotLiveApi whatnotLive;
    private final YouTubeLiveApi youTubeLive;

    private EulerStreamApiClient(ApiClient apiClient) {
        this.apiClient = apiClient;

        // Initialize API instances
        this.accounts = new AccountsApi(apiClient);
        this.analytics = new AnalyticsApi(apiClient);
        this.authentication = new AuthenticationApi(apiClient);
        this.eBayLive = new EBayLiveApi(apiClient);
        this.kickLive = new KickLiveApi(apiClient);
        this.shopeeLive = new ShopeeLiveApi(apiClient);
        this.spiral = new SpiralApi(apiClient);
        this.tikTok = new TikTokApi(apiClient);
        this.captchas = new TikTokCaptchasApi(apiClient);
        this.tikTokLiveAgencies = new TikTokLiveAgenciesApi(apiClient);
        this.alertTargets = new TikTokLiveAlertTargetsApi(apiClient);
        this.alerts = new TikTokLiveAlertsApi(apiClient);
        this.tikTokLiveAnchors = new TikTokLiveAnchorsApi(apiClient);
        this.webcast = new TikTokLiveApi(apiClient);
        this.tikTokLiveEvents = new TikTokLiveEventsApi(apiClient);
        this.tikTokLiveGifts = new TikTokLiveGiftsApi(apiClient);
        this.moderation = new TikTokLiveModerationApi(apiClient);
        this.tikTokLiveRankings = new TikTokLiveRankingsApi(apiClient);
        this.tikTokLiveRooms = new TikTokLiveRoomsApi(apiClient);
        this.tikTokOAuth = new TikTokOAuthApi(apiClient);
        this.tikTokSearch = new TikTokSearchApi(apiClient);
        this.tikTokSigning = new TikTokSigningApi(apiClient);
        this.tikTokUsers = new TikTokUsersApi(apiClient);
        this.tikTokVideos = new TikTokVideosApi(apiClient);
        this.tikTokWebSocketApi = new TikTokWebSocketApiApi(apiClient);
        this.twitchLive = new TwitchLiveApi(apiClient);
        this.whatnotLive = new WhatnotLiveApi(apiClient);
        this.youTubeLive = new YouTubeLiveApi(apiClient);
    }

    /**
     * Get the underlying ApiClient for advanced configuration.
     *
     * @return the ApiClient instance
     */
    public ApiClient getApiClient() {
        return apiClient;
    }

    /**
     * Get the AccountsApi instance.
     *
     * @return the AccountsApi
     */
    public AccountsApi accounts() {
        return accounts;
    }

    /**
     * Get the AnalyticsApi instance.
     *
     * @return the AnalyticsApi
     */
    public AnalyticsApi analytics() {
        return analytics;
    }

    /**
     * Get the AuthenticationApi instance.
     *
     * @return the AuthenticationApi
     */
    public AuthenticationApi authentication() {
        return authentication;
    }

    /**
     * Get the EBayLiveApi instance.
     *
     * @return the EBayLiveApi
     */
    public EBayLiveApi eBayLive() {
        return eBayLive;
    }

    /**
     * Get the KickLiveApi instance.
     *
     * @return the KickLiveApi
     */
    public KickLiveApi kickLive() {
        return kickLive;
    }

    /**
     * Get the ShopeeLiveApi instance.
     *
     * @return the ShopeeLiveApi
     */
    public ShopeeLiveApi shopeeLive() {
        return shopeeLive;
    }

    /**
     * Get the SpiralApi instance.
     *
     * @return the SpiralApi
     */
    public SpiralApi spiral() {
        return spiral;
    }

    /**
     * Get the TikTokApi instance.
     *
     * @return the TikTokApi
     */
    public TikTokApi tikTok() {
        return tikTok;
    }

    /**
     * Get the TikTokCaptchasApi instance.
     *
     * @return the TikTokCaptchasApi
     */
    public TikTokCaptchasApi captchas() {
        return captchas;
    }

    /**
     * Get the TikTokLiveAgenciesApi instance.
     *
     * @return the TikTokLiveAgenciesApi
     */
    public TikTokLiveAgenciesApi tikTokLiveAgencies() {
        return tikTokLiveAgencies;
    }

    /**
     * Get the TikTokLiveAlertTargetsApi instance.
     *
     * @return the TikTokLiveAlertTargetsApi
     */
    public TikTokLiveAlertTargetsApi alertTargets() {
        return alertTargets;
    }

    /**
     * Get the TikTokLiveAlertsApi instance.
     *
     * @return the TikTokLiveAlertsApi
     */
    public TikTokLiveAlertsApi alerts() {
        return alerts;
    }

    /**
     * Get the TikTokLiveAnchorsApi instance.
     *
     * @return the TikTokLiveAnchorsApi
     */
    public TikTokLiveAnchorsApi tikTokLiveAnchors() {
        return tikTokLiveAnchors;
    }

    /**
     * Get the TikTokLiveApi instance.
     *
     * @return the TikTokLiveApi
     */
    public TikTokLiveApi webcast() {
        return webcast;
    }

    /**
     * Get the TikTokLiveEventsApi instance.
     *
     * @return the TikTokLiveEventsApi
     */
    public TikTokLiveEventsApi tikTokLiveEvents() {
        return tikTokLiveEvents;
    }

    /**
     * Get the TikTokLiveGiftsApi instance.
     *
     * @return the TikTokLiveGiftsApi
     */
    public TikTokLiveGiftsApi tikTokLiveGifts() {
        return tikTokLiveGifts;
    }

    /**
     * Get the TikTokLiveModerationApi instance.
     *
     * @return the TikTokLiveModerationApi
     */
    public TikTokLiveModerationApi moderation() {
        return moderation;
    }

    /**
     * Get the TikTokLiveRankingsApi instance.
     *
     * @return the TikTokLiveRankingsApi
     */
    public TikTokLiveRankingsApi tikTokLiveRankings() {
        return tikTokLiveRankings;
    }

    /**
     * Get the TikTokLiveRoomsApi instance.
     *
     * @return the TikTokLiveRoomsApi
     */
    public TikTokLiveRoomsApi tikTokLiveRooms() {
        return tikTokLiveRooms;
    }

    /**
     * Get the TikTokOAuthApi instance.
     *
     * @return the TikTokOAuthApi
     */
    public TikTokOAuthApi tikTokOAuth() {
        return tikTokOAuth;
    }

    /**
     * Get the TikTokSearchApi instance.
     *
     * @return the TikTokSearchApi
     */
    public TikTokSearchApi tikTokSearch() {
        return tikTokSearch;
    }

    /**
     * Get the TikTokSigningApi instance.
     *
     * @return the TikTokSigningApi
     */
    public TikTokSigningApi tikTokSigning() {
        return tikTokSigning;
    }

    /**
     * Get the TikTokUsersApi instance.
     *
     * @return the TikTokUsersApi
     */
    public TikTokUsersApi tikTokUsers() {
        return tikTokUsers;
    }

    /**
     * Get the TikTokVideosApi instance.
     *
     * @return the TikTokVideosApi
     */
    public TikTokVideosApi tikTokVideos() {
        return tikTokVideos;
    }

    /**
     * Get the TikTokWebSocketApiApi instance.
     *
     * @return the TikTokWebSocketApiApi
     */
    public TikTokWebSocketApiApi tikTokWebSocketApi() {
        return tikTokWebSocketApi;
    }

    /**
     * Get the TwitchLiveApi instance.
     *
     * @return the TwitchLiveApi
     */
    public TwitchLiveApi twitchLive() {
        return twitchLive;
    }

    /**
     * Get the WhatnotLiveApi instance.
     *
     * @return the WhatnotLiveApi
     */
    public WhatnotLiveApi whatnotLive() {
        return whatnotLive;
    }

    /**
     * Get the YouTubeLiveApi instance.
     *
     * @return the YouTubeLiveApi
     */
    public YouTubeLiveApi youTubeLive() {
        return youTubeLive;
    }

    /**
     * Create a new builder for EulerStreamApiClient.
     *
     * @return a new Builder instance
     */
    public static Builder builder() {
        return new Builder();
    }

    /**
     * Create a client with default configuration (no API key).
     *
     * @return a new EulerStreamApiClient with default settings
     */
    public static EulerStreamApiClient createDefault() {
        return new Builder().build();
    }

    /**
     * Builder for {@link EulerStreamApiClient}.
     */
    public static class Builder {

        private String basePath = "https://api.eulerstream.com";
        private String apiKey;
        private ApiClient apiClient;

        private Builder() {}

        /**
         * Set the base path (URL) for API requests.
         *
         * @param basePath the base URL
         * @return this builder
         */
        public Builder basePath(String basePath) {
            this.basePath = basePath;
            return this;
        }

        /**
         * Set the API key for authentication.
         *
         * @param apiKey the API key
         * @return this builder
         */
        public Builder apiKey(String apiKey) {
            this.apiKey = apiKey;
            return this;
        }

        /**
         * Provide a fully-configured ApiClient instance.
         * When set, basePath and apiKey on this builder are ignored.
         *
         * @param apiClient the pre-configured ApiClient
         * @return this builder
         */
        public Builder apiClient(ApiClient apiClient) {
            this.apiClient = apiClient;
            return this;
        }

        /**
         * Build the EulerStreamApiClient.
         *
         * @return a configured EulerStreamApiClient
         */
        public EulerStreamApiClient build() {
            ApiClient client = this.apiClient;
            if (client == null) {
                client = new ApiClient();
                client.setBasePath(this.basePath);
                if (this.apiKey != null) {
                    client.setApiKey(this.apiKey);
                }
            }
            return new EulerStreamApiClient(client);
        }
    }
}
