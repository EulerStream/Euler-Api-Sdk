import { AccountsApi,
  AnalyticsApi,
  AuthenticationApi,
  EBayLIVEApi,
  KickLIVEApi,
  ShopeeLIVEApi,
  SpiralApi,
  TikTokApi,
  TikTokCaptchasApi,
  TikTokLIVEApi,
  TikTokLIVEAgenciesApi,
  TikTokLIVEAlertTargetsApi,
  TikTokLIVEAlertsApi,
  TikTokLIVEAnchorsApi,
  TikTokLIVEEventsApi,
  TikTokLIVEGiftsApi,
  TikTokLIVEModerationApi,
  TikTokLIVERankingsApi,
  TikTokLIVERoomsApi,
  TikTokOAuthApi,
  TikTokSearchApi,
  TikTokSigningApi,
  TikTokUsersApi,
  TikTokVideosApi,
  TikTokWebSocketAPIApi,
  TwitchLIVEApi,
  WhatnotLIVEApi,
  YouTubeLIVEApi } from "@/sdk";
import {buildConfig, ClientConfiguration} from "@/utils";

// Exports
export * from './sdk';
export * from './utils';

// Export an API Client
export class EulerApiSdk {

  public readonly accounts: AccountsApi;
  public readonly analytics: AnalyticsApi;
  public readonly authentication: AuthenticationApi;
  public readonly eBayLive: EBayLIVEApi;
  public readonly kickLive: KickLIVEApi;
  public readonly shopeeLive: ShopeeLIVEApi;
  public readonly spiral: SpiralApi;
  public readonly tikTok: TikTokApi;
  public readonly captchas: TikTokCaptchasApi;
  public readonly webcast: TikTokLIVEApi;
  public readonly agencies: TikTokLIVEAgenciesApi;
  public readonly alertTargets: TikTokLIVEAlertTargetsApi;
  public readonly alerts: TikTokLIVEAlertsApi;
  public readonly anchors: TikTokLIVEAnchorsApi;
  public readonly tikTokLiveEvents: TikTokLIVEEventsApi;
  public readonly gifts: TikTokLIVEGiftsApi;
  public readonly moderation: TikTokLIVEModerationApi;
  public readonly rankings: TikTokLIVERankingsApi;
  public readonly rooms: TikTokLIVERoomsApi;
  public readonly tikTokOAuth: TikTokOAuthApi;
  public readonly tikTokSearch: TikTokSearchApi;
  public readonly signing: TikTokSigningApi;
  public readonly tikTokUsers: TikTokUsersApi;
  public readonly tikTokVideos: TikTokVideosApi;
  public readonly tikTokWebSocketAPI: TikTokWebSocketAPIApi;
  public readonly twitchLive: TwitchLIVEApi;
  public readonly whatnotLive: WhatnotLIVEApi;
  public readonly youTubeLive: YouTubeLIVEApi;
  public readonly configuration: ClientConfiguration;

  /**
   * EulerStream API Client
   *
   * @param config The configuration for the API client
   */
  constructor(
      config: Partial<ClientConfiguration> = {}
  ) {

    // Build the config
    this.configuration = buildConfig(config);

    // Set up the APIs
    this.accounts = new AccountsApi(this.configuration);
    this.analytics = new AnalyticsApi(this.configuration);
    this.authentication = new AuthenticationApi(this.configuration);
    this.eBayLive = new EBayLIVEApi(this.configuration);
    this.kickLive = new KickLIVEApi(this.configuration);
    this.shopeeLive = new ShopeeLIVEApi(this.configuration);
    this.spiral = new SpiralApi(this.configuration);
    this.tikTok = new TikTokApi(this.configuration);
    this.captchas = new TikTokCaptchasApi(this.configuration);
    this.webcast = new TikTokLIVEApi(this.configuration);
    this.agencies = new TikTokLIVEAgenciesApi(this.configuration);
    this.alertTargets = new TikTokLIVEAlertTargetsApi(this.configuration);
    this.alerts = new TikTokLIVEAlertsApi(this.configuration);
    this.anchors = new TikTokLIVEAnchorsApi(this.configuration);
    this.tikTokLiveEvents = new TikTokLIVEEventsApi(this.configuration);
    this.gifts = new TikTokLIVEGiftsApi(this.configuration);
    this.moderation = new TikTokLIVEModerationApi(this.configuration);
    this.rankings = new TikTokLIVERankingsApi(this.configuration);
    this.rooms = new TikTokLIVERoomsApi(this.configuration);
    this.tikTokOAuth = new TikTokOAuthApi(this.configuration);
    this.tikTokSearch = new TikTokSearchApi(this.configuration);
    this.signing = new TikTokSigningApi(this.configuration);
    this.tikTokUsers = new TikTokUsersApi(this.configuration);
    this.tikTokVideos = new TikTokVideosApi(this.configuration);
    this.tikTokWebSocketAPI = new TikTokWebSocketAPIApi(this.configuration);
    this.twitchLive = new TwitchLIVEApi(this.configuration);
    this.whatnotLive = new WhatnotLIVEApi(this.configuration);
    this.youTubeLive = new YouTubeLIVEApi(this.configuration);

  }

}

export default EulerApiSdk;

/** @deprecated Use {@link EulerApiSdk} instead. This name will be removed in a future major version. */
export const EulerStreamApiClient = EulerApiSdk;
/** @deprecated Use {@link EulerApiSdk} instead. This name will be removed in a future major version. */
export type EulerStreamApiClient = EulerApiSdk;
