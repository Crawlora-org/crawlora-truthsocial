import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class TruthSocialClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountLookup(params: OperationParamsMap["truthsocial-account-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  accountStatuses(params: OperationParamsMap["truthsocial-account-statuses"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  ads(params?: OperationParamsMap["truthsocial-ads"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupLookup(params: OperationParamsMap["truthsocial-group-lookup"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  groupTimeline(params: OperationParamsMap["truthsocial-group-timeline"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  instance(params?: OperationParamsMap["truthsocial-instance"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  landingStatuses(params?: OperationParamsMap["truthsocial-landing-statuses"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  oembed(params: OperationParamsMap["truthsocial-oembed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  status(params: OperationParamsMap["truthsocial-status"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  subscriptionPlans(params?: OperationParamsMap["truthsocial-subscription-plans"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tvLiveShows(params?: OperationParamsMap["truthsocial-tv-live-shows"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  video(params: OperationParamsMap["truthsocial-video"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoStatuses(params?: OperationParamsMap["truthsocial-video-statuses"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountLookup(params: OperationParamsMap["truthsocial-account-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  accountStatuses(params: OperationParamsMap["truthsocial-account-statuses"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  ads(params?: OperationParamsMap["truthsocial-ads"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupLookup(params: OperationParamsMap["truthsocial-group-lookup"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  groupTimeline(params: OperationParamsMap["truthsocial-group-timeline"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  instance(params?: OperationParamsMap["truthsocial-instance"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  landingStatuses(params?: OperationParamsMap["truthsocial-landing-statuses"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  oembed(params: OperationParamsMap["truthsocial-oembed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  status(params: OperationParamsMap["truthsocial-status"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  subscriptionPlans(params?: OperationParamsMap["truthsocial-subscription-plans"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tvLiveShows(params?: OperationParamsMap["truthsocial-tv-live-shows"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  video(params: OperationParamsMap["truthsocial-video"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoStatuses(params?: OperationParamsMap["truthsocial-video-statuses"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  accountLookup(...args: OperationRequestArgs<"truthsocial-account-lookup">): Promise<OperationResponseMap["truthsocial-account-lookup"]>;
  accountStatuses(...args: OperationRequestArgs<"truthsocial-account-statuses">): Promise<OperationResponseMap["truthsocial-account-statuses"]>;
  ads(...args: OperationRequestArgs<"truthsocial-ads">): Promise<OperationResponseMap["truthsocial-ads"]>;
  groupLookup(...args: OperationRequestArgs<"truthsocial-group-lookup">): Promise<OperationResponseMap["truthsocial-group-lookup"]>;
  groupTimeline(...args: OperationRequestArgs<"truthsocial-group-timeline">): Promise<OperationResponseMap["truthsocial-group-timeline"]>;
  instance(...args: OperationRequestArgs<"truthsocial-instance">): Promise<OperationResponseMap["truthsocial-instance"]>;
  landingStatuses(...args: OperationRequestArgs<"truthsocial-landing-statuses">): Promise<OperationResponseMap["truthsocial-landing-statuses"]>;
  oembed(...args: OperationRequestArgs<"truthsocial-oembed">): Promise<OperationResponseMap["truthsocial-oembed"]>;
  status(...args: OperationRequestArgs<"truthsocial-status">): Promise<OperationResponseMap["truthsocial-status"]>;
  subscriptionPlans(...args: OperationRequestArgs<"truthsocial-subscription-plans">): Promise<OperationResponseMap["truthsocial-subscription-plans"]>;
  tvLiveShows(...args: OperationRequestArgs<"truthsocial-tv-live-shows">): Promise<OperationResponseMap["truthsocial-tv-live-shows"]>;
  video(...args: OperationRequestArgs<"truthsocial-video">): Promise<OperationResponseMap["truthsocial-video"]>;
  videoStatuses(...args: OperationRequestArgs<"truthsocial-video-statuses">): Promise<OperationResponseMap["truthsocial-video-statuses"]>;
}
export { TruthSocialClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default TruthSocialClient;
