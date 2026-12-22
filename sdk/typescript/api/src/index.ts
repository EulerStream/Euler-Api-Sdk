import { AccountsApi,
  AnalyticsApi,
  AuthenticationApi,
  TikTokApi,
  TikTokCaptchasApi,
  TikTokOAuthApi,
  TikTokSearchApi,
  TikTokSigningApi,
  TikTokUsersApi,
  TikTokVideosApi } from "@/sdk";
import {buildConfig, ClientConfiguration} from "@/utils";

// Exports
export * from './sdk';
export * from './utils';

// Export an API Client
export class TikTokApiSdk {

  public readonly accounts: AccountsApi;
  public readonly analytics: AnalyticsApi;
  public readonly authentication: AuthenticationApi;
  public readonly tikTok: TikTokApi;
  public readonly captchas: TikTokCaptchasApi;
  public readonly tikTokOAuth: TikTokOAuthApi;
  public readonly tikTokSearch: TikTokSearchApi;
  public readonly signing: TikTokSigningApi;
  public readonly tikTokUsers: TikTokUsersApi;
  public readonly tikTokVideos: TikTokVideosApi;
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
    this.tikTok = new TikTokApi(this.configuration);
    this.captchas = new TikTokCaptchasApi(this.configuration);
    this.tikTokOAuth = new TikTokOAuthApi(this.configuration);
    this.tikTokSearch = new TikTokSearchApi(this.configuration);
    this.signing = new TikTokSigningApi(this.configuration);
    this.tikTokUsers = new TikTokUsersApi(this.configuration);
    this.tikTokVideos = new TikTokVideosApi(this.configuration);

  }

}

export default TikTokApiSdk;

/** @deprecated Use {@link TikTokApiSdk} instead. This name will be removed in a future major version. */
export const EulerStreamApiClient = TikTokApiSdk;
/** @deprecated Use {@link TikTokApiSdk} instead. This name will be removed in a future major version. */
export type EulerStreamApiClient = TikTokApiSdk;
