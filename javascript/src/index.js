import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TruthSocialClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-truthsocial-js/0.1.0" });
    this["accountLookup"] = (...args) => this.request("truthsocial-account-lookup", ...args);
    this["accountStatuses"] = (...args) => this.request("truthsocial-account-statuses", ...args);
    this["ads"] = (...args) => this.request("truthsocial-ads", ...args);
    this["groupLookup"] = (...args) => this.request("truthsocial-group-lookup", ...args);
    this["groupTimeline"] = (...args) => this.request("truthsocial-group-timeline", ...args);
    this["instance"] = (...args) => this.request("truthsocial-instance", ...args);
    this["landingStatuses"] = (...args) => this.request("truthsocial-landing-statuses", ...args);
    this["oembed"] = (...args) => this.request("truthsocial-oembed", ...args);
    this["status"] = (...args) => this.request("truthsocial-status", ...args);
    this["subscriptionPlans"] = (...args) => this.request("truthsocial-subscription-plans", ...args);
    this["tvLiveShows"] = (...args) => this.request("truthsocial-tv-live-shows", ...args);
    this["video"] = (...args) => this.request("truthsocial-video", ...args);
    this["videoStatuses"] = (...args) => this.request("truthsocial-video-statuses", ...args);
  }
}

export { TruthSocialClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TruthSocialClient;
